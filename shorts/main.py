"""Make one Short from start to finish, and (optionally) upload it.

    python -m shorts.main            # make a video and upload it
    python -m shorts.main --no-upload  # make a video only (for testing)
"""
import argparse
import json
import os
import random
import shutil
import time
from datetime import datetime, timezone

from . import config
from .footage import download_clips
from .render import render, write_captions
from .review import ReviewFailed, check_voice, review
from .script import fact_check, revise_script, write_script
from . import stats
from .voice import make_voiceover


def load_history() -> dict:
    if config.HISTORY_FILE.exists():
        return json.loads(config.HISTORY_FILE.read_text())
    return {"videos": [], "used_clip_ids": []}


def save_history(history: dict) -> None:
    config.DATA_DIR.mkdir(exist_ok=True)
    config.HISTORY_FILE.write_text(json.dumps(history, indent=2) + "\n")


MODE = config.NICHE  # remember "mix" before run() changes config.NICHE


STORY_OFF = False  # set when story parts keep failing in this batch (e.g. image site down)
PLAYLIST_QUEUE: list[tuple[str, str]] = []  # (series, video id) added to playlists after the batch


BLOCKY_OFF = False  # set when the blocky queue is empty or failing in this batch


def pick_niche(history: dict) -> str:
    """Fixed niche, or for "mix" (Ameer 2026-12-04): BLOCKY_PER_DAY ready-made blocky stories from the queue,
    then an even split between the MIX categories (2 facts + 2 gaming), plus the older optional
    story/pet slots (both 0 by default now)."""
    if MODE != "mix":
        return MODE
    mix = [n for n in config.MIX if n in config.NICHES] or ["facts"]
    today = datetime.now(timezone.utc).strftime("%Y%m%d")
    posted = [v for v in history["videos"] if v.get("youtube_id") and v["date"].startswith(today)]
    count = lambda niche: sum(1 for v in posted if v.get("niche") == niche)  # noqa: E731
    if not BLOCKY_OFF and count("blocky") < config.BLOCKY_PER_DAY:
        return "blocky"
    stories = count("spooky_story")
    regular = len(posted) - stories - count("blocky")
    s_target = config.STORIES_PER_DAY
    r_target = max(config.VIDEOS_PER_RUN - s_target - config.BLOCKY_PER_DAY, 1)
    if s_target and not STORY_OFF and stories < s_target and (regular >= r_target or stories * r_target <= regular * s_target):
        return "spooky_story"
    pets = count("pets")
    if config.PETS_PER_DAY and pets < config.PETS_PER_DAY and pets <= regular - pets:
        return "pets"
    mix = [n for n in mix if n != "pets"] or mix
    # even split: the category with the fewest Shorts today goes next (ties: the one used least recently)
    least = min(count(n) for n in mix)
    fresh = [n for n in mix if count(n) == least]
    last = {v.get("niche"): i for i, v in enumerate(history["videos"])}
    return min(fresh, key=lambda n: last.get(n, -1))


def run_blocky(upload_video: bool, history: dict) -> dict:
    """Post the oldest ready-made blocky Short from the queue (made and checked on Ameer's PC)."""
    from . import blocky
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    work = config.OUT_DIR / stamp
    work.mkdir(parents=True, exist_ok=True)
    done = {v.get("queue_name") for v in history["videos"] if v.get("queue_name")}
    got = blocky.take(work, skip=done)
    if not got:
        raise QueueEmpty("the blocky queue is empty")
    meta, mp4, item = got
    print(f"Category this run: blocky\n    Queued: {item['name']}\n    Title: {meta['title']}")
    hashtags = meta.get("hashtags", [])
    description = (f"{meta.get('description', '')}\n\n{' '.join(hashtags)} #shorts\n\n"
                   "A fictional story. Animation: original blocky 3D characters. Voiceover: AI-generated.")
    tags = config.NICHES["blocky"]["tags"] + [h.lstrip("#") for h in hashtags]
    entry = {"date": stamp, "topic": meta.get("topic", meta["title"]), "title": meta["title"], "niche": "blocky",
             "queue_name": item["name"]}
    if upload_video:
        from .upload import upload
        print("Uploading to YouTube...")
        entry["youtube_id"] = upload(mp4, meta["title"], description, tags)
        print(f"    Live: https://youtube.com/shorts/{entry['youtube_id']}")
        history["videos"].append(entry)
        save_history(history)  # saved before anything else can fail, so it is never posted twice
        try:
            blocky.remove(item)
        except Exception as e:  # noqa: BLE001
            print(f"    !! could not remove it from the queue: {e}")
        shutil.rmtree(work, ignore_errors=True)
        left = len(blocky.queued())
        print(f"    {left} blocky Shorts left in the queue" + ("  !! REFILL SOON" if left < 2 * config.BLOCKY_PER_DAY else ""))
    else:
        global BLOCKY_OFF
        print(f"Skipped upload (--no-upload); {item['name']} stays in the queue.")
        BLOCKY_OFF = True  # a test run shows one blocky Short, then the regular ones
    return entry


class QueueEmpty(Exception):
    pass


def run(upload_video: bool = True, history: dict | None = None, niche: str | None = None) -> dict:
    history = history if history is not None else load_history()
    niche = niche or pick_niche(history)
    if niche == "blocky":
        return run_blocky(upload_video, history)
    config.NICHE = niche
    if not os.getenv("VOICE"):
        config.VOICE = config.NICHES[niche]["voice"]
    print(f"Category this run: {niche}")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    work = config.OUT_DIR / stamp
    work.mkdir(parents=True, exist_ok=True)

    story = config.NICHES[niche].get("story", False)
    print("1/6 Writing script with AI...")
    if story:
        from . import story as series
        series_state = series.load_series()
        s = series.write_part(series_state)
    else:
        s = write_script([v["topic"] for v in history["videos"] if v.get("topic")],  # all categories, so no repeats across them
                         stats.winners(niche),
                         [v["title"] for v in history["videos"] if v.get("title")])
    print(f"    Topic: {s['topic']}\n    Title: {s['title']}")
    if not story:
        problems = fact_check(s)
        for _ in range(2):  # let the writer fix what the checker flagged, then check again
            if not problems:
                break
            print("    fact check found problems, fixing: " + "; ".join(problems)[:400])
            s = revise_script(s, problems)
            print(f"    Revised title: {s['title']}")
            problems = fact_check(s)
        if problems:
            print("    FACT CHECK FAILED: " + "; ".join(problems))
            history["videos"].append({"date": stamp, "topic": s["topic"], "title": s["title"],
                                      "niche": niche, "rejected": True})
            raise ReviewFailed("fact check: " + "; ".join(problems))
    (work / "script.json").write_text(json.dumps(s, indent=2))

    print("2/6 Recording AI voiceover...")
    words = make_voiceover(s["script"], work / "voice.mp3")
    voice_problems = check_voice(work / "voice.mp3", words)
    if voice_problems:
        print("    voice problem, recording again: " + "; ".join(voice_problems))
        words = make_voiceover(s["script"], work / "voice.mp3")
        voice_problems = check_voice(work / "voice.mp3", words)
        if voice_problems:
            history["videos"].append({"date": stamp, "topic": s["topic"], "title": s["title"],
                                      "niche": niche, "rejected": True})
            raise ReviewFailed("; ".join(voice_problems))

    used = {str(x) for x in history["used_clip_ids"]}
    if story:
        print("3/6 Making AI scene pictures...")
        clips, credits = series.make_scenes(s, work / "scenes"), [{"site": "AI", "by": "AI-generated scenes"}]
        if len(clips) < 8:  # picture site was slow: show each scene twice in a row (zoom in, then a different move)
            clips = [c for c in clips for _ in (0, 1)]
        label = "Scary story"
    else:
        print("3/6 Downloading background clips...")
        clips, credits = download_clips(s["footage_queries"], work, used)
        label = config.NICHES[niche].get("label", "")

    print("4/6 Editing the video...")
    write_captions(words, work / "captions.ass", s.get("on_screen_hook", ""), s.get("highlight_words", []),
                   label=label, words_per_line=1 if story else 2)
    seconds = render(clips, work / "voice.mp3", work / "captions.ass", work / "short.mp4", story=story)
    print(f"    Done: {work / 'short.mp4'} ({seconds:.1f}s)")

    print("5/6 Reviewing the video...")
    try:
        review(work / "short.mp4", seconds, s)
    except ReviewFailed:
        # remember the topic so the remake picks something new
        history["videos"].append({"date": stamp, "topic": s["topic"], "title": s["title"],
                                  "niche": niche, "rejected": True})
        raise

    sites = " and ".join(sorted({c["site"] for c in credits}))
    credit_line = "Footage: " + ", ".join(sorted({str(c["by"]) for c in credits})) + f" via {sites}"
    links = ""
    if story:
        credit_line = "A fictional story. Scenes: AI-generated."
        links = series.part_links(series_state, s["part"])
        links = f"{links}\n\n" if links else ""
    description = f"{links}{s['description']}\n\n{' '.join(s['hashtags'])} #shorts\n\n{credit_line}\nVoiceover: AI-generated."
    tags = config.NICHES[config.NICHE]["tags"] + [h.lstrip("#") for h in s["hashtags"]]

    entry = {"date": stamp, "topic": s["topic"], "title": s["title"], "niche": config.NICHE}
    if upload_video:
        from .upload import upload
        print("6/6 Uploading to YouTube...")
        video_id = upload(work / "short.mp4", s["title"], description, tags)
        entry["youtube_id"] = video_id
        print(f"    Live: https://youtube.com/shorts/{video_id}")
    else:
        print("6/6 Skipped upload (--no-upload).")

    if story:
        entry["series"] = s["series_name"]
        entry["part"] = s["part"]
        if upload_video:
            series.record_part(series_state, s, entry.get("youtube_id"))
            series.save_series(series_state)
            PLAYLIST_QUEUE.append(("Scary Stories", entry.get("youtube_id")))  # one playlist for all full stories
    history["videos"].append(entry)
    history["used_clip_ids"] = sorted(used)[-3000:]
    if upload_video:
        save_history(history)
    if upload_video:
        shutil.rmtree(work, ignore_errors=True)  # keep the repo small
    return entry


def run_batch(count: int, upload_video: bool) -> None:
    """Make several different Shorts in one go; categories take turns between them."""
    global STORY_OFF, BLOCKY_OFF
    history = load_history()
    if upload_video and os.getenv("GITHUB_EVENT_NAME") == "schedule":
        now = datetime.now(timezone.utc)
        if now.hour >= 12:
            # GitHub sometimes starts the morning schedule many hours late. Posting in the evening
            # bunches uploads against tomorrow morning's batch and trips YouTube's rolling upload
            # limit, so late scheduled runs do nothing (the 07:43 / 11:00 checks cover the morning).
            print(f"Scheduled run started late ({now:%H:%M} UTC), skipping to keep uploads in the morning.")
            return
        today = now.strftime("%Y%m%d")
        done = sum(1 for v in history["videos"] if v.get("youtube_id") and v["date"].startswith(today))
        if done >= count:
            print(f"Already uploaded {done} Shorts today, nothing to do.")
            return
        count -= done
    if upload_video:
        print("Checking how earlier Shorts are doing...")
        stats.refresh(history)
    made, failed = [], 0
    # Keep going until `count` Shorts are posted: a slot that fails (every version rejected,
    # or an error) gets replaced by an extra slot, up to EXTRA_SLOTS extra tries in total.
    n, extra = 0, 0
    while len(made) < count:
        if n >= count + extra:
            if extra >= config.EXTRA_SLOTS:
                print(f"!! Still {count - len(made)} short of the target after {extra} extra tries, stopping.")
                break
            extra += 1
            print(f"\n(extra try {extra} of {config.EXTRA_SLOTS} to reach {count})")
        print(f"\n===== Short {len(made) + 1} of {count} =====")
        niche = pick_niche(history)
        for attempt in range(1, config.REVIEW_ATTEMPTS + 1):
            try:
                made.append(run(upload_video, history, niche))
                break
            except ReviewFailed:
                print(f"!! Reviewer rejected attempt {attempt} of {config.REVIEW_ATTEMPTS}, making a new one")
            except Exception as e:  # noqa: BLE001 - one bad video shouldn't stop the rest
                print(f"!! Short failed: {type(e).__name__}: {e}")
                if niche == "blocky":
                    # queue empty or download failed: no more blocky Shorts this batch, make a regular one
                    BLOCKY_OFF = True
                    niche = pick_niche(history)
                    print(f"   switching this slot to {niche}")
                    continue
                if type(e).__name__ == "ScenesFailed":
                    # picture sites are down: no more stories this batch, make a regular video now
                    STORY_OFF = True
                    niche = pick_niche(history)
                    print(f"   switching this slot to {niche}")
                    continue
                if "quotaExceeded" in str(e) or "uploadLimitExceeded" in str(e):
                    print("!! YouTube upload limit reached for today, stopping.")
                    return _summary(made, failed + 1)
                if attempt < config.REVIEW_ATTEMPTS:  # e.g. Gemini busy (503): wait, then try again
                    print("   waiting 60s and trying again")
                    time.sleep(60)
        else:
            print("!! No version of this Short worked, trying another topic")
            failed += 1
            if niche == "spooky_story":  # don't burn every extra try on stories
                STORY_OFF = True
            elif niche == pick_niche(history):  # nothing was recorded: move the rotation on anyway
                history["videos"].append({"date": "skip", "topic": "", "title": "", "niche": niche, "rejected": True})
        n += 1
    _summary(made, failed)


def _playlists() -> None:
    """After every upload is done (so playlist adds never eat quota a Short still needs)."""
    while PLAYLIST_QUEUE:
        name, vid = PLAYLIST_QUEUE.pop(0)
        stats.add_to_playlist(name, vid)


def _summary(made: list[dict], failed: int) -> None:
    _playlists()
    print(f"\nDone: {len(made)} approved, {failed} not posted.")
    for e in made:
        print(f"  [{e['niche']}] {e['title']}" + (f"  https://youtube.com/shorts/{e['youtube_id']}" if e.get("youtube_id") else ""))
    if not made:
        raise SystemExit(1)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--no-upload", action="store_true", help="make the videos but don't post them")
    p.add_argument("--count", type=int, default=config.VIDEOS_PER_RUN, help="how many Shorts to make")
    a = p.parse_args()
    run_batch(a.count, upload_video=not a.no_upload)
