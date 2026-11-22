"""Step 3: download free, licensed background clips.

Two free sources are supported. The robot uses whichever key you have:

* Pexels  (PEXELS_API_KEY)   https://www.pexels.com/license/
* Pixabay (PIXABAY_API_KEY)  https://pixabay.com/service/license-summary/

Both allow free commercial use, which keeps the channel safe from copyright
claims. Each video uses several different clips chosen to match the script,
and clips are never reused, so no two Shorts look the same.
"""
import os
import random
from pathlib import Path

import requests

from . import config


# ---------------------------------------------------------------- Pexels ----
def _pexels_search(query: str) -> list[dict]:
    r = requests.get("https://api.pexels.com/videos/search", timeout=30,
                     headers={"Authorization": os.environ["PEXELS_API_KEY"]},
                     params={"query": query, "orientation": "portrait", "per_page": 15, "size": "medium"})
    r.raise_for_status()
    results = []
    for v in r.json().get("videos", []):
        files = [f for f in v.get("video_files", []) if f.get("height") and f.get("width")]
        portrait = [f for f in files if f["height"] > f["width"] and f["height"] >= 1280]
        pool = sorted(portrait or files, key=lambda f: abs(f["height"] - 1920))
        if pool:
            results.append({"id": f"pexels:{v['id']}", "duration": v.get("duration", 0),
                            "link": pool[0]["link"], "portrait": bool(portrait),
                            "by": v.get("user", {}).get("name", "Pexels"), "site": "Pexels"})
    return results


# --------------------------------------------------------------- Pixabay ----
def _pixabay_search(query: str) -> list[dict]:
    r = requests.get("https://pixabay.com/api/videos/", timeout=30, params={
        "key": os.environ["PIXABAY_API_KEY"], "q": query[:100], "per_page": 30, "safesearch": "true",
        "order": "popular"})
    r.raise_for_status()
    results = []
    for v in r.json().get("hits", []):
        sizes = [s for s in v.get("videos", {}).values() if s.get("url") and s.get("height")]
        if not sizes:
            continue
        portrait = [s for s in sizes if s["height"] > s["width"]]
        pool = sorted(portrait or sizes, key=lambda s: abs(s["height"] - (1920 if portrait else 1080)))
        results.append({"id": f"pixabay:{v['id']}", "duration": v.get("duration", 0),
                        "link": pool[0]["url"], "portrait": bool(portrait),
                        "by": v.get("user", "Pixabay"), "site": "Pixabay"})
    # Pixabay has no portrait filter, so put the vertical clips first
    results.sort(key=lambda x: not x["portrait"])
    return results


def _pexels_photos(query: str) -> list[dict]:
    r = requests.get("https://api.pexels.com/v1/search", timeout=30,
                     headers={"Authorization": os.environ["PEXELS_API_KEY"]},
                     params={"query": query, "orientation": "portrait", "per_page": 15})
    r.raise_for_status()
    return [{"id": f"pexels-photo:{p['id']}", "link": p["src"]["large2x"],
             "by": p.get("photographer", "Pexels"), "site": "Pexels"} for p in r.json().get("photos", [])]


def _pixabay_photos(query: str) -> list[dict]:
    r = requests.get("https://pixabay.com/api/", timeout=30, params={
        "key": os.environ["PIXABAY_API_KEY"], "q": query[:100], "image_type": "photo",
        "orientation": "vertical", "per_page": 20, "safesearch": "true", "min_height": 1600,
        "order": "popular"})
    r.raise_for_status()
    return [{"id": f"pixabay-photo:{h['id']}", "link": h.get("largeImageURL") or h["webformatURL"],
             "by": h.get("user", "Pixabay"), "site": "Pixabay"} for h in r.json().get("hits", [])]


def _search_photos(query: str) -> list[dict]:
    if os.getenv("PEXELS_API_KEY"):
        return _pexels_photos(query)
    if os.getenv("PIXABAY_API_KEY"):
        return _pixabay_photos(query)
    return []


def _search(query: str) -> list[dict]:
    if os.getenv("PEXELS_API_KEY"):
        return _pexels_search(query)
    if os.getenv("PIXABAY_API_KEY"):
        return _pixabay_search(query)
    raise RuntimeError("No clip source: add a PEXELS_API_KEY or PIXABAY_API_KEY secret.")


def _download(link: str, path: Path) -> None:
    with requests.get(link, stream=True, timeout=120) as dl:
        dl.raise_for_status()
        with open(path, "wb") as f:
            for part in dl.iter_content(1 << 20):
                f.write(part)


def _too_dark(path: Path) -> bool:
    """Very dark clips/photos read as a black screen after the darkening filter, so skip them.
    Samples the average brightness (0-255) at a few points in the file."""
    import subprocess
    still = path.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-vf",
                          ("" if still else "fps=1,") + "scale=64:-2,signalstats,metadata=print:key=lavfi.signalstats.YAVG",
                          "-frames:v", "8", "-f", "null", "-"], capture_output=True, text=True).stderr
    vals = [float(x.split("=")[1]) for x in out.split() if x.startswith("lavfi.signalstats.YAVG=")]
    return bool(vals) and min(vals) < 35


def download_clips(queries: list[str], folder: Path, used_ids: set[str]) -> tuple[list[Path], list[dict]]:
    """Up to MAX_CLIPS videos plus MAX_PHOTOS photos, mixed together in script order."""
    hint = config.NICHES[config.NICHE]["footage_hint"].split(", ")
    terms = queries + random.sample(hint, k=min(3, len(hint)))
    videos, photos, credits = [], [], []
    for i, query in enumerate(terms):
        if len(videos) < config.MAX_CLIPS:
            try:
                found = [v for v in _search(query) if v["id"] not in used_ids and 4 <= v["duration"] <= 60]
            except requests.RequestException as e:
                print(f"    clip search failed for {query!r}: {e}")
                found = []
            for clip in random.sample(found[:6], k=min(2, len(found[:6]))):
                if len(videos) >= config.MAX_CLIPS:
                    break
                path = folder / f"clip_{len(videos)}.mp4"
                try:
                    _download(clip["link"], path)
                except requests.RequestException:
                    continue
                used_ids.add(clip["id"])
                if _too_dark(path):
                    path.unlink(missing_ok=True)
                    continue
                videos.append(path)
                credits.append({"by": clip["by"], "site": clip["site"]})
        if len(photos) < config.MAX_PHOTOS:
            try:
                found = [p for p in _search_photos(query) if p["id"] not in used_ids]
            except requests.RequestException:
                found = []
            if found:
                pic = random.choice(found[:5])
                path = folder / f"photo_{len(photos)}.jpg"
                try:
                    _download(pic["link"], path)
                    used_ids.add(pic["id"])
                    if _too_dark(path):
                        path.unlink(missing_ok=True)
                        raise requests.RequestException("too dark")
                    photos.append(path)
                    credits.append({"by": pic["by"], "site": pic["site"]})
                except requests.RequestException:
                    pass
    if not videos and not photos:
        raise RuntimeError("No stock clips found for these search terms.")
    # interleave: mostly video, a photo every 2-3 shots
    mixed, pi = [], 0
    for k, v in enumerate(videos):
        mixed.append(v)
        if k % 2 == 1 and pi < len(photos):
            mixed.append(photos[pi]); pi += 1
    mixed += photos[pi:]
    print(f"    {len(videos)} video clips + {len(photos)} photos")
    return mixed, credits
