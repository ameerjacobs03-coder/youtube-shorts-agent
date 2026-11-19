"""Make one Short from start to finish, and (optionally) upload it.

    python -m shorts.main            # make a video and upload it
    python -m shorts.main --no-upload  # make a video only (for testing)
"""
import argparse
import json
import os
import shutil
from datetime import datetime, timezone

from . import config
from .footage import download_clips
from .render import render, write_captions
from .script import write_script
from .voice import make_voiceover


def load_history() -> dict:
    if config.HISTORY_FILE.exists():
        return json.loads(config.HISTORY_FILE.read_text())
    return {"videos": [], "used_clip_ids": []}


def save_history(history: dict) -> None:
    config.DATA_DIR.mkdir(exist_ok=True)
    config.HISTORY_FILE.write_text(json.dumps(history, indent=2) + "\n")


def pick_niche(history: dict) -> str:
    """Fixed niche, or rotate through config.MIX so categories take turns."""
    if config.NICHE != "mix":
        return config.NICHE
    mix = [n for n in config.MIX if n in config.NICHES] or ["facts"]
    last = next((v.get("niche") for v in reversed(history["videos"]) if v.get("niche") in mix), None)
    return mix[(mix.index(last) + 1) % len(mix)] if last else mix[0]


def run(upload_video: bool = True) -> dict:
    history = load_history()
    niche = pick_niche(history)
    config.NICHE = niche
    if not os.getenv("VOICE"):
        config.VOICE = config.NICHES[niche]["voice"]
    print(f"Category this run: {niche}")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    work = config.OUT_DIR / stamp
    work.mkdir(parents=True, exist_ok=True)

    print("1/5 Writing script with AI...")
    s = write_script([v["topic"] for v in history["videos"] if v.get("niche", niche) == niche])
    print(f"    Topic: {s['topic']}\n    Title: {s['title']}")
    (work / "script.json").write_text(json.dumps(s, indent=2))

    print("2/5 Recording AI voiceover...")
    words = make_voiceover(s["script"], work / "voice.mp3")

    print("3/5 Downloading background clips...")
    used = {str(x) for x in history["used_clip_ids"]}
    clips, credits = download_clips(s["footage_queries"], work, used)

    print("4/5 Editing the video...")
    write_captions(words, work / "captions.ass", s.get("on_screen_hook", ""), s.get("highlight_words", []))
    seconds = render(clips, work / "voice.mp3", work / "captions.ass", work / "short.mp4")
    print(f"    Done: {work / 'short.mp4'} ({seconds:.1f}s)")

    sites = " and ".join(sorted({c["site"] for c in credits}))
    credit_line = "Footage: " + ", ".join(sorted({str(c["by"]) for c in credits})) + f" via {sites}"
    description = f"{s['description']}\n\n{' '.join(s['hashtags'])} #shorts\n\n{credit_line}\nVoiceover: AI-generated."
    tags = config.NICHES[config.NICHE]["tags"] + [h.lstrip("#") for h in s["hashtags"]]

    entry = {"date": stamp, "topic": s["topic"], "title": s["title"], "niche": config.NICHE}
    if upload_video:
        from .upload import upload
        print("5/5 Uploading to YouTube...")
        video_id = upload(work / "short.mp4", s["title"], description, tags)
        entry["youtube_id"] = video_id
        print(f"    Live: https://youtube.com/shorts/{video_id}")
    else:
        print("5/5 Skipped upload (--no-upload).")

    history["videos"].append(entry)
    history["used_clip_ids"] = sorted(used)[-2000:]
    save_history(history)
    if upload_video:
        shutil.rmtree(work, ignore_errors=True)  # keep the repo small
    return entry


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--no-upload", action="store_true", help="make the video but don't post it")
    run(upload_video=not p.parse_args().no_upload)
