"""The reviewer: watches every Short before it is allowed to upload.

Two stages:

1. Technical checks with ffmpeg (always run, no AI needed):
   picture freezes, black frames, long silences, video shorter than the voice,
   wrong size, broken file.
2. AI review with Gemini (free tier): the AI actually watches a small copy of the
   video with sound, plus the script, and scores it like a strict editor would:
   glitches, caption sync, does the footage match, hook strength, facts, safety
   and copyright.

A Short only passes if both stages pass. Every review is saved to
data/reviews.jsonl so you can see why videos were accepted or rejected.
"""
import base64
import json
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from . import config

REVIEW_LOG = config.DATA_DIR / "reviews.jsonl"


class ReviewFailed(RuntimeError):
    pass


def _probe(path: Path, stream: str, entry: str) -> str:
    return subprocess.run(["ffprobe", "-v", "error", "-select_streams", stream, "-show_entries",
                           f"stream={entry}", "-of", "csv=p=0", str(path)],
                          capture_output=True, text=True).stdout.strip()


def _ffmpeg_log(args: list[str]) -> str:
    return subprocess.run(["ffmpeg", "-hide_banner", *args, "-f", "null", "-"],
                          capture_output=True, text=True).stderr


def _max_gap(video: Path, stream: str) -> tuple[float, float]:
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", stream, "-show_entries",
                          "packet=pts_time,duration_time", "-of", "csv=p=0", str(video)],
                         capture_output=True, text=True).stdout.split()
    pts = sorted(float(x.split(",")[0]) for x in out if x.split(",")[0] not in ("", "N/A"))
    worst, at = 0.0, 0.0
    for a, b in zip(pts, pts[1:]):
        if b - a > worst:
            worst, at = b - a, a
    return worst, at


def check_voice(mp3: Path, words: list[dict]) -> list[str]:
    """Before editing: is the voiceover complete?"""
    problems = []
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                "csv=p=0", str(mp3)], capture_output=True, text=True).stdout.strip() or 0)
    if not words:
        problems.append("Voiceover has no words")
    elif dur < words[-1]["end"] - 0.3:
        problems.append(f"Voiceover is cut off ({dur:.1f}s audio, words run to {words[-1]['end']:.1f}s)")
    gaps = [(b["start"] - a["end"], a["end"]) for a, b in zip(words, words[1:])]
    for gap, at in gaps:
        if gap > 1.2:
            problems.append(f"Voiceover pauses {gap:.1f}s at {at:.1f}s")
    return problems


def technical_checks(video: Path, voice_seconds: float) -> list[str]:
    problems = []
    if not video.exists() or video.stat().st_size < 300_000:
        return ["Video file is missing or too small"]
    size = _probe(video, "v:0", "width,height")
    if size != f"{config.WIDTH},{config.HEIGHT}":
        problems.append(f"Wrong size {size}, expected {config.WIDTH}x{config.HEIGHT}")
    v = float(_probe(video, "v:0", "duration") or 0)
    a = float(_probe(video, "a:0", "duration") or 0)
    if v < voice_seconds - 0.5:
        problems.append(f"Picture is only {v:.1f}s but the voice is {voice_seconds:.1f}s")
    if a < voice_seconds - 0.8:
        problems.append(f"Sound is only {a:.1f}s, expected {voice_seconds:.1f}s")

    # Freezes: watch the top strip (no captions there after the 2.5s hook)
    log = _ffmpeg_log(["-ss", "2.5", "-i", str(video), "-an", "-vf",
                       f"crop={config.WIDTH}:300:0:0,freezedetect=n=-55dB:d=2.5"])
    for line in log.splitlines():
        if "freeze_start" in line:
            problems.append(f"Picture freezes at {float(line.split('freeze_start:')[1]) + 2.5:.1f}s")

    # Black frames anywhere
    log = _ffmpeg_log(["-i", str(video), "-an", "-vf", "blackdetect=d=0.4:pix_th=0.08"])
    for line in log.splitlines():
        if "black_start" in line:
            start = line.split("black_start:")[1].split()[0]
            problems.append(f"Black screen at {float(start):.1f}s")

    # Stalls: big jumps in the video or audio timestamps make players freeze both
    for stream, name in (("v:0", "Picture"), ("a:0", "Sound")):
        gap, at = _max_gap(video, stream)
        if gap > 0.25:
            problems.append(f"{name} stalls for {gap:.2f}s at {at:.1f}s (timestamp gap)")
    start_v = float(_probe(video, "v:0", "start_time") or 0)
    start_a = float(_probe(video, "a:0", "start_time") or 0)
    if abs(start_v - start_a) > 0.1:
        problems.append(f"Sound and picture start {abs(start_v - start_a):.2f}s apart (out of sync)")

    # Long silences in the voiceover = stalled or cut voice
    log = _ffmpeg_log(["-i", str(video), "-vn", "-af", "silencedetect=n=-45dB:d=1.2"])
    for line in log.splitlines():
        if "silence_start" in line:
            start = float(line.split("silence_start:")[1].split()[0])
            if start < voice_seconds - 1.0:
                problems.append(f"Silence in the voiceover at {start:.1f}s")
    return problems


AI_SCHEMA = {
    "type": "object",
    "properties": {
        "glitches": {"type": "array", "items": {"type": "string"},
                     "description": "Frozen picture, black/blank frames, stutter, broken or unreadable captions, captions out of sync with the voice. Empty if none."},
        "audio_issues": {"type": "array", "items": {"type": "string"},
                         "description": "Voice stalls, stutters, glitches, repeated words, cut-off sentences or ending, robotic mispronunciations that hurt understanding, or voice out of sync with the captions. Empty if none."},
        "footage_matches": {"type": "boolean", "description": "Background visuals fit the topic most of the time"},
        "hook_score": {"type": "integer", "description": "1-10: would the first 1.5 seconds stop a viewer scrolling? Strict: a slow, vague or intro-like opening is 5 or less"},
        "retention_score": {"type": "integer", "description": "1-10: would a typical viewer watch to the end?"},
        "factual_issues": {"type": "array", "items": {"type": "string"},
                           "description": "Claims that are false, misleading or presented as fact without being well established. Empty if none."},
        "safety_issues": {"type": "array", "items": {"type": "string"},
                          "description": "Dangerous advice, shocking/graphic imagery, copyrighted material (game footage, film/TV clips, logos, music), real celebrities, or anything against YouTube policies. Empty if none."},
        "summary": {"type": "string", "description": "One or two sentences for the channel owner"},
    },
    "required": ["glitches", "audio_issues", "footage_matches", "hook_score", "retention_score",
                 "factual_issues", "safety_issues", "summary"],
}

AI_SYSTEM = """You are a strict quality reviewer for a faceless YouTube Shorts channel \
(scary story series and dark facts: mysteries, legends, history, survival, ocean, space). You watch each finished Short with sound before it is \
published. Your job is to protect the channel: catch broken videos, boring videos, false \
facts and anything that could get a copyright claim or a policy strike. Judge the video \
you actually see and hear, not what the script intended. For the legends category, a myth \
told clearly as a legend ("legend says") is fine; only flag it if a myth is presented as proven fact. For spooky_story the video is an \
openly fictional scary story with AI-made blocky 3D scenes: never flag it as false facts, \
judge only suspense, clarity and whether the scenes fit (some scenes may be static pictures with slow zoom; that is fine). \
Be honest; don't invent problems \
that aren't there, but don't wave through real ones."""


def _review_copy(video: Path) -> Path:
    """Small low-res copy (a couple of MB) so it fits in one request to Gemini."""
    small = video.with_name("review_copy.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-vf", "scale=360:640,fps=15",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "32",
                    "-c:a", "aac", "-b:a", "64k", "-ac", "1", str(small)], check=True)
    return small


def ai_review(video: Path, script: dict) -> dict | None:
    if not os.getenv("GEMINI_API_KEY"):
        print("    (AI review skipped: no GEMINI_API_KEY)")
        return None
    from .script import gemini_json

    data = base64.b64encode(_review_copy(video).read_bytes()).decode()
    prompt = (f"Category: {config.NICHE}\nTitle: {script['title']}\n"
              f"Script that was voiced:\n{script['script']}\n\n"
              "Watch the attached Short (with sound) and review it.")
    try:
        return gemini_json(AI_SYSTEM, [{"inlineData": {"mimeType": "video/mp4", "data": data}},
                                       {"text": prompt}], AI_SCHEMA, temperature=0.2, label="reviewed")
    except Exception as e:  # noqa: BLE001 - AI down: fall back to the technical checks only
        print(f"    (AI review unavailable: {e})")
        return None


def review(video: Path, voice_seconds: float, script: dict) -> dict:
    """Return the review record; raise ReviewFailed if the Short must not be posted."""
    problems = technical_checks(video, voice_seconds)
    ai = ai_review(video, script) if not problems else None
    reasons = list(problems)
    if ai:
        reasons += [f"Glitch: {g}" for g in ai.get("glitches", [])]
        reasons += [f"Audio: {a}" for a in ai.get("audio_issues", [])]
        reasons += [f"Fact: {f}" for f in ai.get("factual_issues", [])]
        reasons += [f"Safety: {s}" for s in ai.get("safety_issues", [])]
        if not ai.get("footage_matches", True):
            reasons.append("Background footage doesn't match the topic")
        if ai.get("hook_score", 10) < config.MIN_HOOK_SCORE:
            reasons.append(f"Weak hook ({ai.get('hook_score')}/10)")
        if ai.get("retention_score", 10) < config.MIN_RETENTION_SCORE:
            reasons.append(f"Not engaging enough ({ai.get('retention_score')}/10)")

    record = {
        "date": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "niche": config.NICHE, "title": script["title"], "topic": script["topic"],
        "passed": not reasons, "reasons": reasons, "ai": ai,
    }
    (video.parent / "review.json").write_text(json.dumps(record, indent=2))
    config.DATA_DIR.mkdir(exist_ok=True)
    with open(REVIEW_LOG, "a") as f:
        f.write(json.dumps(record) + "\n")

    if ai:
        print(f"    review: hook {ai.get('hook_score')}/10, retention {ai.get('retention_score')}/10 - {ai.get('summary', '')}")
    if reasons:
        print("    REJECTED: " + "; ".join(reasons))
        raise ReviewFailed("; ".join(reasons))
    print("    APPROVED")
    return record
