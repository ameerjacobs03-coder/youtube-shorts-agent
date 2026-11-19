"""Step 3: download free, licensed vertical clips from Pexels.

Pexels videos are free to use commercially (https://www.pexels.com/license/),
which keeps the channel safe from copyright claims. Each video uses several
different clips chosen to match the script, so no two Shorts look the same.
"""
import os
import random
from pathlib import Path

import requests

from . import config

API = "https://api.pexels.com/videos/search"


def _best_file(video: dict) -> str | None:
    files = [f for f in video.get("video_files", []) if f.get("height") and f.get("width")]
    portrait = [f for f in files if f["height"] > f["width"] and f["height"] >= 1280]
    pool = portrait or files
    if not pool:
        return None
    # closest to 1920 tall without being huge
    pool.sort(key=lambda f: abs(f["height"] - 1920))
    return pool[0]["link"]


def download_clips(queries: list[str], folder: Path, used_ids: set[int]) -> tuple[list[Path], list[dict]]:
    headers = {"Authorization": os.environ["PEXELS_API_KEY"]}
    hint = config.NICHES[config.NICHE]["footage_hint"].split(", ")
    paths, credits = [], []
    for i, query in enumerate(queries + random.sample(hint, k=min(2, len(hint)))):
        if len(paths) >= 6:
            break
        r = requests.get(API, headers=headers, timeout=30, params={
            "query": query, "orientation": "portrait", "per_page": 15, "size": "medium",
        })
        r.raise_for_status()
        videos = [v for v in r.json().get("videos", [])
                  if v["id"] not in used_ids and 4 <= v.get("duration", 0) <= 60]
        if not videos:
            continue
        video = random.choice(videos[:8])
        link = _best_file(video)
        if not link:
            continue
        path = folder / f"clip_{i}.mp4"
        with requests.get(link, stream=True, timeout=120) as dl:
            dl.raise_for_status()
            with open(path, "wb") as f:
                for part in dl.iter_content(1 << 20):
                    f.write(part)
        used_ids.add(video["id"])
        paths.append(path)
        credits.append({"id": video["id"], "by": video.get("user", {}).get("name", "Pexels"),
                        "url": video.get("url")})
    if not paths:
        raise RuntimeError("No Pexels clips found for these search terms.")
    return paths, credits
