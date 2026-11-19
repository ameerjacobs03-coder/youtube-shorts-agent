"""Step 2: turn the script into an AI voiceover.

Main option: free Microsoft Edge neural voices (edge-tts), which also give the
exact timing of every word for the captions. If that service refuses (it
sometimes blocks cloud servers), we retry with other voices, and as a last
resort use Google's free text-to-speech (gTTS) with estimated word timings.
"""
import asyncio
import json
import subprocess
import time
from pathlib import Path

from . import config

BACKUP_VOICES = ["en-US-AndrewNeural", "en-US-GuyNeural", "en-US-AriaNeural", "en-US-JennyNeural"]


async def _edge(text: str, voice: str, rate: str, mp3_path: Path) -> list[dict]:
    import edge_tts

    words = []
    communicate = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
    with open(mp3_path, "wb") as f:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                # offsets are in 100-nanosecond units
                start = chunk["offset"] / 10_000_000
                words.append({"text": chunk["text"], "start": start,
                              "end": start + chunk["duration"] / 10_000_000})
    return words


def _duration(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json",
                          str(path)], capture_output=True, text=True, check=True).stdout
    return float(json.loads(out)["format"]["duration"])


def _gtts(text: str, mp3_path: Path) -> list[dict]:
    from gtts import gTTS

    raw = mp3_path.with_suffix(".raw.mp3")
    gTTS(text, lang="en", tld="com").save(str(raw))
    # gTTS talks slowly; speed it up a little and trim silence at the start
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af",
                    "silenceremove=start_periods=1:start_threshold=-45dB,atempo=1.2", str(mp3_path)],
                   check=True)
    # No timing info from gTTS: spread words over the audio by their length
    tokens = text.split()
    total = _duration(mp3_path)
    weights = [len(t) + 2 + (4 if t[-1] in ".!?" else 1 if t[-1] in ",;:" else 0) for t in tokens]
    scale, t, words = total / sum(weights), 0.0, []
    for tok, w in zip(tokens, weights):
        words.append({"text": tok.strip('"'), "start": t, "end": t + w * scale * 0.9})
        t += w * scale
    return words


def make_voiceover(text: str, mp3_path: Path) -> list[dict]:
    voices = [config.VOICE] + [v for v in BACKUP_VOICES if v != config.VOICE]
    for i, voice in enumerate(voices):
        for rate in (config.VOICE_RATE, "+0%"):
            try:
                words = asyncio.run(_edge(text, voice, rate, mp3_path))
                if words and mp3_path.stat().st_size > 1000:
                    print(f"    (voice: {voice})")
                    return words
            except Exception as e:  # noqa: BLE001 - any failure: try the next option
                print(f"    edge-tts {voice} {rate} failed: {type(e).__name__}: {e}")
            time.sleep(2)
    print("    Falling back to Google text-to-speech (gTTS)")
    return _gtts(text, mp3_path)
