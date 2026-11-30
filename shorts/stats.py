"""Learn from results: read each posted Short's views and keep making more of what works.

Needs the YouTube login to include the "manage your YouTube account" permission (see SETUP.md,
"Let the robot learn from its views"). With the old upload-only login everything here quietly
does nothing and the robot works exactly as before.

* refresh(history): saves views/likes/comments per video into data/stats.json.
* niche_weights(): categories whose Shorts get more views are picked a bit more often.
* winners(): titles of the best Shorts, shown to the script writer as examples.
* add_to_playlist(): each spooky series gets its own public playlist. Called only after the
  whole batch is uploaded, because each add costs 50 of the 10,000 daily API quota units and an
  upload costs 1,600: playlist adds must never use up the quota a Short still needs.
"""
import json
import os
from datetime import datetime, timedelta, timezone

from . import config

STATS_FILE = config.DATA_DIR / "stats.json"
_DISABLED = False  # set when the login can't read/manage the channel, so we only warn once


def _yt():
    from .upload import _youtube
    return _youtube()


def _no_access(e: Exception) -> bool:
    global _DISABLED
    text = str(e)
    if "insufficient" in text.lower() or "403" in text or "invalid_scope" in text:
        if not _DISABLED:
            print("    (stats/playlists skipped: the YouTube login only allows uploads. "
                  "See SETUP.md 'Let the robot learn from its views'.)")
        _DISABLED = True
        return True
    return False


def load() -> dict:
    if STATS_FILE.exists():
        return json.loads(STATS_FILE.read_text())
    return {"videos": {}, "playlists": {}}


def save(stats: dict) -> None:
    config.DATA_DIR.mkdir(exist_ok=True)
    STATS_FILE.write_text(json.dumps(stats, indent=2, sort_keys=True) + "\n")


def refresh(history: dict) -> dict:
    """Fetch the latest numbers for every posted Short (50 per API call, ~1 quota unit each)."""
    stats = load()
    if _DISABLED or not os.getenv("YOUTUBE_REFRESH_TOKEN"):
        return stats
    posted = {v["youtube_id"]: v for v in history["videos"] if v.get("youtube_id")}
    ids = list(posted)
    try:
        yt = _yt()
        for i in range(0, len(ids), 50):
            resp = yt.videos().list(part="statistics", id=",".join(ids[i:i + 50])).execute()
            for item in resp.get("items", []):
                st = item.get("statistics", {})
                v = posted[item["id"]]
                stats["videos"][item["id"]] = {
                    "views": int(st.get("viewCount", 0)), "likes": int(st.get("likeCount", 0)),
                    "comments": int(st.get("commentCount", 0)), "niche": v.get("niche"),
                    "title": v.get("title"), "posted": v.get("date"),
                }
    except Exception as e:  # noqa: BLE001 - stats are a bonus, never stop posting for them
        if not _no_access(e):
            print(f"    (stats unavailable: {e})")
        return stats
    save(stats)
    top = sorted(stats["videos"].values(), key=lambda x: -x["views"])[:3]
    print(f"    stats updated for {len(stats['videos'])} Shorts; best: "
          + "; ".join(f"{t['title']} ({t['views']} views)" for t in top))
    return stats


def _mature(stats: dict) -> list[dict]:
    """Shorts at least 2 days old, so a video posted this morning doesn't look like a flop."""
    cutoff = (datetime.now(timezone.utc) - timedelta(days=2)).strftime("%Y%m%d")
    return [v for v in stats.get("videos", {}).values() if (v.get("posted") or "99999999")[:8] <= cutoff]


def niche_weights(niches: list[str]) -> dict[str, float]:
    """Average views per category vs the channel average, kept between 0.5x and 2x so every
    category still gets tried (one lucky video shouldn't take over the channel)."""
    vids = _mature(load())
    overall = sum(v["views"] for v in vids) / len(vids) if vids else 0
    weights = {}
    for n in niches:
        mine = [v["views"] for v in vids if v.get("niche") == n]
        if len(mine) < 3 or overall <= 0:
            weights[n] = 1.0
        else:
            weights[n] = min(2.0, max(0.5, (sum(mine) / len(mine)) / overall))
    return weights


def winners(niche: str | None = None, n: int = 5) -> list[str]:
    vids = [v for v in _mature(load()) if v.get("views", 0) > 0 and v.get("niche") != "spooky_story"]
    if niche:
        same = [v for v in vids if v.get("niche") == niche]
        vids = same if len(same) >= 3 else vids
    vids.sort(key=lambda v: -v["views"])
    return [f"{v['title']} ({v['views']} views)" for v in vids[:n]]


def add_to_playlist(series_name: str, video_id: str) -> None:
    """One public playlist per spooky series, so viewers can binge it in order."""
    if _DISABLED or not video_id:
        return
    stats = load()
    try:
        yt = _yt()
        pl = stats["playlists"].get(series_name)
        if not pl:
            resp = yt.playlists().insert(part="snippet,status", body={
                "snippet": {"title": f"{series_name} - full scary story series"[:150],
                            "description": f"Every part of the scary story series {series_name}, in order. A fictional story."},
                "status": {"privacyStatus": "public"}}).execute()
            pl = stats["playlists"][series_name] = resp["id"]
        yt.playlistItems().insert(part="snippet", body={"snippet": {
            "playlistId": pl, "resourceId": {"kind": "youtube#video", "videoId": video_id}}}).execute()
        save(stats)
        print(f"    added to playlist https://youtube.com/playlist?list={pl}")
    except Exception as e:  # noqa: BLE001
        if not _no_access(e):
            print(f"    (playlist skipped: {e})")
