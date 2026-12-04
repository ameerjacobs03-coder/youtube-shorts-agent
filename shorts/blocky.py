"""Blocky-character story Shorts, made ahead of time on Ameer's PC (Blox Studio kit + Blender) and kept
in a queue: the assets of the GitHub release tagged BLOCKY_RELEASE (default "blocky-queue").

Each queued Short is two assets with the same name: <name>.mp4 and <name>.json
({"title": ..., "description": ..., "hashtags": [...]}). The robot posts the oldest first
(names sort in order, e.g. 2026-12-04_01) and deletes both assets once the upload worked.
"""
import json
import os
from pathlib import Path

import requests

from . import config

API = "https://api.github.com"


def _repo() -> str | None:
    return os.getenv("GITHUB_REPOSITORY")


def _headers() -> dict:
    return {"Authorization": f"Bearer {os.getenv('GITHUB_TOKEN', '')}", "Accept": "application/vnd.github+json"}


def _release() -> dict | None:
    if not _repo() or not os.getenv("GITHUB_TOKEN"):
        return None
    r = requests.get(f"{API}/repos/{_repo()}/releases/tags/{config.BLOCKY_RELEASE}", headers=_headers(), timeout=30)
    return r.json() if r.ok else None


def queued() -> list[dict]:
    """Queued Shorts, oldest first: [{"name", "mp4": asset, "json": asset}, ...] (only complete pairs)."""
    rel = _release()
    if not rel:
        return []
    assets = {a["name"]: a for a in rel.get("assets", [])}
    names = sorted(n[:-4] for n in assets if n.endswith(".mp4") and n[:-4] + ".json" in assets)
    return [{"name": n, "mp4": assets[n + ".mp4"], "json": assets[n + ".json"]} for n in names]


def _download(asset: dict, dest: Path) -> None:
    h = dict(_headers(), Accept="application/octet-stream")
    with requests.get(asset["url"], headers=h, stream=True, timeout=300) as r:
        r.raise_for_status()
        with open(dest, "wb") as f:
            for chunk in r.iter_content(1 << 20):
                f.write(chunk)


def take(work: Path, skip: set | None = None) -> tuple[dict, Path, dict] | None:
    """Download the oldest queued Short into `work` (names in `skip` were already posted: they are
    removed from the queue). Returns (meta, mp4 path, queue item) or None."""
    q = queued()
    for item in [i for i in q if i["name"] in (skip or set())]:
        remove(item)
        q.remove(item)
    if not q:
        return None
    item = q[0]
    mp4, meta = work / "short.mp4", work / "meta.json"
    _download(item["mp4"], mp4)
    _download(item["json"], meta)
    return json.loads(meta.read_text(encoding="utf-8")), mp4, item


def remove(item: dict) -> None:
    """Delete a posted Short from the queue (both assets)."""
    for a in (item["mp4"], item["json"]):
        requests.delete(f"{API}/repos/{_repo()}/releases/assets/{a['id']}", headers=_headers(), timeout=30)
