"""Make AscendLab TikToks and (optionally) send them to the TikTok inbox as drafts.

    python -m tiktok.main --count 3            # make 3 videos, keep them in output/tiktok/
    python -m tiktok.main --count 3 --inbox    # ...and send them to Ameer's TikTok inbox

Ameer opens TikTok, taps the inbox notification, pastes the caption from captions.md, adds a
sound if he likes and posts. TikTok allows at most 5 drafts waiting in the inbox per 24 hours,
so the daily workflow sends 3 in the morning and 3 in the afternoon.
"""
import argparse
import base64
import json
import os
import subprocess
import random
import shutil
import traceback
from datetime import datetime, timezone
from pathlib import Path

import requests

from shorts import config as sconfig
from shorts import footage
from shorts.voice import make_voiceover

from . import brand, writer
from .render import duration, render

ROOT = Path(__file__).resolve().parent.parent
HISTORY = ROOT / "data" / "tiktok_history.json"
OUT = ROOT / "output" / "tiktok"
UA = {"User-Agent": "Mozilla/5.0 (AscendLab video robot)"}


def load_history() -> dict:
    return json.loads(HISTORY.read_text()) if HISTORY.exists() else {"videos": [], "used_clip_ids": []}


def save_history(h: dict) -> None:
    HISTORY.parent.mkdir(exist_ok=True)
    h["used_clip_ids"] = h["used_clip_ids"][-800:]
    HISTORY.write_text(json.dumps(h, indent=2) + "\n")


def pick(h: dict, taken: list[tuple[str, str]]) -> tuple[str, str]:
    """Product and video idea used least recently (gummies less often: fewer safe things to say)."""
    recent = [(v["product"], v["angle"]) for v in h["videos"][-40:]] + taken
    def last(seq, x):
        idx = [i for i, s in enumerate(seq) if s == x]
        return idx[-1] if idx else -1
    prods = list(brand.PRODUCTS)
    pw = [1 if k == "gummies" else 3 for k in prods]
    order = sorted(prods, key=lambda p: (last([r[0] for r in recent], p), random.random()))
    product = random.choices(order[:4], weights=[pw[prods.index(p)] for p in order[:4]])[0]
    angles = [a for a in brand.ANGLES if not (a == "ingredient" and not brand.PRODUCTS[product]["ingredients"])]
    angle = sorted(angles, key=lambda a: (last([r[1] for r in recent], a), random.random()))[0]
    return product, angle


def _get(url: str, path: Path) -> Path | None:
    try:
        r = requests.get(url, timeout=60, headers=UA)
        r.raise_for_status()
        path.write_bytes(r.content)
        return path
    except requests.RequestException as e:
        print(f"    could not download {url}: {e}")
        return None


LOOK_SCHEMA = {"type": "object", "properties": {"ok": {"type": "boolean"}, "reason": {"type": "string"}},
               "required": ["ok", "reason"]}
LOOK_SYSTEM = """You pick stock footage for a premium skincare brand's TikToks (dark, clean, modern look). \
Say ok only if the frame is a clean, good-looking shot that clearly fits a skincare, haircare or self-care \
routine: serum or oil drops, droppers, bottles, cream or gel textures, water drops, splashes or mist, a \
bathroom or vanity shelf, hands applying a product, skin or hair close-ups, eye patches, rosemary, coffee \
for a morning routine. Reject anything else: holiday or seasonal decoration, unrelated food, landscapes, \
people doing unrelated things, visible text, logos or watermarks, blurry or ugly frames, anything medical, \
gloomy or a before-and-after comparison."""

# extra search terms that usually return on-brand shots
SAFE_QUERIES = ["serum drop", "cosmetic cream texture", "water drop macro", "skincare products",
                "dropper bottle", "face mist", "bathroom shelf", "water splash slow motion"]


CHECKS = {"left": 12, "down": False}  # Gemini free tier is shared with the YouTube robot: keep this cheap


def looks_right(clip: Path, product: dict) -> bool:
    """One quick Gemini look at a frame. If Gemini is busy or out of quota, stop using stock clips for
    this run (the video then uses only product photos) instead of waiting on retries."""
    if CHECKS["down"] or CHECKS["left"] <= 0:
        return False
    CHECKS["left"] -= 1
    frame = clip.with_suffix(".jpg")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1", "-i", str(clip), "-frames:v", "1",
                    "-vf", "scale=360:-2", str(frame)], check=False)
    if not frame.exists():
        return False
    body = {"systemInstruction": {"parts": [{"text": LOOK_SYSTEM}]},
            "contents": [{"role": "user", "parts": [
                {"inline_data": {"mime_type": "image/jpeg", "data": base64.b64encode(frame.read_bytes()).decode()}},
                {"text": f"Video about: {product['name']}. Does this frame fit?"}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0.1,
                                 "responseSchema": writer._gemini_schema(LOOK_SCHEMA)}}
    for model in sconfig.GEMINI_MODELS[:2]:
        try:
            r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                              json=body, timeout=60, headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]})
        except requests.RequestException:
            continue
        if r.status_code == 200:
            out = json.loads("".join(x.get("text", "") for x in r.json()["candidates"][0]["content"]["parts"]))
            if not out.get("ok"):
                print(f"    clip rejected: {out.get('reason', '')[:120]}")
            return bool(out.get("ok"))
        print(f"    clip check {model}: {r.status_code}")
    CHECKS["down"] = True
    print("    clip check unavailable: using product photos only for the rest of this run")
    return False


def gather(product_key: str, data: dict, folder: Path, used: set[str]) -> tuple[list[Path], Path | None, list[dict]]:
    p = brand.PRODUCTS[product_key]
    photos = [x for i, u in enumerate(p["images"]) if (x := _get(u, folder / f"product_{i}.webp"))]
    cat = brand.CATEGORY_IMAGES.get(p["area"])
    if cat and cat not in p["images"] and (x := _get(cat, folder / "category.webp")):
        photos.append(x)
    if data.get("angle") == "routine":
        for tag, u in brand.ROUTINE_IMAGES.items():
            if (x := _get(u, folder / f"routine_{tag}.webp")):
                photos.append(x)
    clips, credits = [], []
    queries = data["footage_queries"][:5] + random.sample(p["footage"], k=3) + random.sample(SAFE_QUERIES, k=4)
    for q in queries:
        if len(clips) >= 5 or CHECKS["down"] or CHECKS["left"] <= 0:
            break
        try:
            found = [c for c in footage._search(q) if c["id"] not in used and 3 <= c["duration"] <= 60]
        except Exception as e:  # noqa: BLE001
            print(f"    clip search failed for {q!r}: {e}")
            continue
        for c in found[:2]:
            path = folder / f"clip_{len(clips)}.mp4"
            try:
                footage._download(c["link"], path)
            except requests.RequestException:
                continue
            used.add(c["id"])
            if footage._too_dark(path) or not looks_right(path, p):
                path.unlink(missing_ok=True)
                continue
            clips.append(path)
            credits.append({"by": c["by"], "site": c["site"], "query": q})
            break
    if not photos and not clips:
        raise RuntimeError("no product photos or stock clips")
    # eye-catching texture first, then the product, then alternate
    media, pi, ci = [], 0, 0
    pattern = ["c", "p", "c", "p", "c", "c", "p", "c", "p", "c"]
    for slot in pattern:
        if slot == "p" and photos:
            media.append(photos[pi % len(photos)]); pi += 1
        elif clips and ci < len(clips):
            media.append(clips[ci]); ci += 1
        elif photos:
            media.append(photos[pi % len(photos)]); pi += 1
    return media, (photos[0] if photos else None), credits


def make_one(n: int, product_key: str, angle: str, h: dict) -> dict:
    p = brand.PRODUCTS[product_key]
    folder = OUT / f"{n:02d}_{product_key}"
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    print(f"\n=== Video {n}: {p['short']} / {angle}")
    data = writer.write(product_key, angle, [v.get("topic", "") for v in h["videos"]])
    data["angle"] = angle
    print(f"    hook: {data['on_screen_hook']}\n    script: {data['script']}")
    sconfig.VOICE = "en-ZA-LukeNeural" if p["area"] == "hair" and n % 2 else "en-ZA-LeahNeural"
    sconfig.VOICE_RATE = "+6%"
    audio = folder / "voice.mp3"
    words = make_voiceover(data["script"], audio)
    used = set(h["used_clip_ids"])
    CHECKS["left"] = 12
    media, end_img, credits = gather(product_key, data, folder, used)
    video = folder / "video.mp4"
    secs = render(media, end_img, audio, words, data, p, video)
    real = duration(video)
    if not 8 <= real <= 30:
        raise RuntimeError(f"video is {real:.1f}s long, expected 10-20s")
    caption = f"{data['caption']}\n\n{' '.join(data['hashtags'])}"
    (folder / "caption.txt").write_text(caption + "\n", encoding="utf-8")
    (folder / "script.json").write_text(json.dumps({**data, "credits": credits}, indent=2))
    h["used_clip_ids"] = sorted(used)
    print(f"    done: {video} ({secs:.1f}s)")
    return {"date": datetime.now(timezone.utc).isoformat(timespec="minutes"), "product": product_key,
            "angle": angle, "topic": data["topic"], "hook": data["on_screen_hook"], "seconds": round(real, 1),
            "video": str(video.relative_to(ROOT)), "caption": caption}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--count", type=int, default=3)
    ap.add_argument("--inbox", action="store_true", help="send each video to the TikTok inbox as a draft")
    ap.add_argument("--product", default="", help="comma list of product keys to use, in order (tests)")
    ap.add_argument("--angle", default="", help="comma list of video ideas to use, in order (tests)")
    a = ap.parse_args()
    h = load_history()
    OUT.mkdir(parents=True, exist_ok=True)
    forced_p = [x for x in a.product.split(",") if x]
    forced_a = [x for x in a.angle.split(",") if x]
    made, taken, tries = [], [], 0
    while len(made) < a.count and tries < a.count + 3:
        tries += 1
        prod, ang = pick(h, taken)
        k = len(made)
        if k < len(forced_p):
            prod = forced_p[k]
        if k < len(forced_a):
            ang = forced_a[k]
        taken.append((prod, ang))
        try:
            v = make_one(len(made) + 1, prod, ang, h)
        except Exception as e:  # noqa: BLE001 - skip this one, try another idea
            print(f"    FAILED ({e}); trying another")
            traceback.print_exc()
            continue
        if a.inbox:
            from .inbox import send_draft
            try:
                v["publish_id"] = send_draft(ROOT / v["video"])
            except Exception as e:  # noqa: BLE001 - the video is still in the release for a manual upload
                print(f"    TikTok inbox upload failed: {e}")
                v["inbox_error"] = str(e)[:300]
        made.append(v)
        h["videos"].append({k2: v[k2] for k2 in v if k2 != "caption"})
        save_history(h)
    md = [f"# AscendLab TikToks, {datetime.now(timezone.utc):%d %b %Y}\n"]
    for i, v in enumerate(made, 1):
        sent = "sent to your TikTok inbox" if v.get("publish_id") else "download and upload it yourself"
        md.append(f"## {i}. {brand.PRODUCTS[v['product']]['short']} ({v['seconds']}s, {sent})\n\n"
                  f"Hook: {v['hook']}\n\nCaption to paste:\n\n```\n{v['caption']}\n```\n")
    (OUT / "captions.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))
    if len(made) < a.count:
        raise SystemExit(f"Only made {len(made)} of {a.count} videos")


if __name__ == "__main__":
    main()
