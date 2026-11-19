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
        "key": os.environ["PIXABAY_API_KEY"], "q": query[:100], "per_page": 30, "safesearch": "true"})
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


def _search(query: str) -> list[dict]:
    if os.getenv("PEXELS_API_KEY"):
        return _pexels_search(query)
    if os.getenv("PIXABAY_API_KEY"):
        return _pixabay_search(query)
    raise RuntimeError("No clip source: add a PEXELS_API_KEY or PIXABAY_API_KEY secret.")


def download_clips(queries: list[str], folder: Path, used_ids: set[str]) -> tuple[list[Path], list[dict]]:
    hint = config.NICHES[config.NICHE]["footage_hint"].split(", ")
    paths, credits = [], []
    for i, query in enumerate(queries + random.sample(hint, k=min(2, len(hint)))):
        if len(paths) >= 8:
            break
        found = [v for v in _search(query) if v["id"] not in used_ids and 4 <= v["duration"] <= 60]
        if not found:
            continue
        clip = random.choice(found[:8])
        path = folder / f"clip_{i}.mp4"
        with requests.get(clip["link"], stream=True, timeout=120) as dl:
            dl.raise_for_status()
            with open(path, "wb") as f:
                for part in dl.iter_content(1 << 20):
                    f.write(part)
        used_ids.add(clip["id"])
        paths.append(path)
        credits.append({"by": clip["by"], "site": clip["site"]})
    if not paths:
        raise RuntimeError("No stock clips found for these search terms.")
    return paths, credits
