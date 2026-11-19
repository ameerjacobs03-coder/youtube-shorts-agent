"""Step 2: turn the script into an AI voiceover (free Microsoft Edge voices).

Also returns the timing of every word so we can make TikTok-style captions.
"""
import asyncio
from pathlib import Path

import edge_tts

from . import config


async def _speak(text: str, mp3_path: Path) -> list[dict]:
    words = []
    communicate = edge_tts.Communicate(
        text, config.VOICE, rate=config.VOICE_RATE, boundary="WordBoundary"
    )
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


def make_voiceover(text: str, mp3_path: Path) -> list[dict]:
    return asyncio.run(_speak(text, mp3_path))
