"""Spooky story series: numbered parts with cliffhangers, told over AI-made low-poly 3D scenes.

* data/series.json remembers the current series (name, premise, how the characters look,
  a summary of each part) so every part continues the same story.
* About 5 parts per series: the last one is a finale, then a brand-new series starts.
* Scenes are made by free image AI: Gemini's image model (same GEMINI_API_KEY) first,
  then Pollinations (free, no key), and dark Pixabay photos as a last resort.
  The style is generic blocky / low-poly 3D: no game names, logos, UI or real game assets.
"""
import base64
import json
import os
import random
import re
import time
import urllib.parse
from pathlib import Path

import requests

from . import config
from .script import gemini_json

IMAGE_BUDGET = int(os.getenv("STORY_IMAGE_SECONDS", "720"))  # give up on pictures after 12 minutes


class ScenesFailed(RuntimeError):
    """The free picture sites are down: make a regular video instead."""


SERIES_FILE = config.DATA_DIR / "series.json"
PARTS_PER_SERIES = int(os.getenv("STORY_PARTS", "5"))
STYLE = ("bright glossy 3D render in the style of a kids' online block-building sandbox game, NOT realistic, NOT a photo. "
         "Every person is a blocky avatar: cube head with a simple painted face, rectangular torso, straight block arms and legs, "
         "smooth plastic materials, bold solid colours (red, blue, green, yellow outfits). The world is built from simple "
         "studded plastic blocks and flat baseplates: blocky houses, block trees, block streetlamps. "
         "Several OTHER blocky avatar characters are in the scene too (neighbours, friends, kids in the background), "
         "night, eerie lighting, fog, moonlight, vertical 9:16 composition, "
         "no text, no logos, no brand names, no user interface, no watermark")

SCHEMA = {
    "type": "object",
    "properties": {
        "series_name": {"type": "string", "description": "Series name, 2-4 words, creepy and catchy (keep it exactly the same for every part)"},
        "premise": {"type": "string", "description": "One-paragraph premise of the whole series (keep it, refine only if new)"},
        "characters_look": {"type": "string", "description": "How the main characters and the creature look as blocky avatar characters (cube head, block limbs, outfit colours), so every scene draws them the same"},
        "topic": {"type": "string", "description": "Short label: series name + part number"},
        "title": {"type": "string", "description": "YouTube title (no Part number) under 70 characters that a stranger would search or click: name the fear in plain words, then ' (Part N)'. E.g. 'If your mom calls you from outside, don\'t answer (Part 2)'. Not just the series name"},
        "on_screen_hook": {"type": "string", "description": "3-5 creepy words shown huge from the very first frame, ALL CAPS, must work on mute"},
        "hook": {"type": "string", "description": "First spoken sentence, 3-7 words, said in under 1.5 seconds, instant danger or mystery"},
        "script": {"type": "string", "description": "Full voiceover starting with the hook, 80-100 words (35-40 seconds), first person, ends on a cliffhanger (or the twist ending in the finale)"},
        "highlight_words": {"type": "array", "items": {"type": "string"}, "description": "6-12 single scary key words from the script"},
        "scene_prompts": {"type": "array", "items": {"type": "string"},
                          "description": "Include 2-5 other blocky characters in most scenes (friends, neighbours, kids, a crowd) as well as the main ones. 10-12 image prompts, one per beat of the script in order (the FIRST one is the scariest, most eye-catching image: it is the first frame and the thumbnail) (a new scene every 3 seconds). Each describes one concrete scene (place, who is in it, camera angle, light), e.g. 'empty suburban street at night, one porch light flickering, tall faceless figure under a streetlamp far away, low angle'. No text, brands or game names"},
        "part_summary": {"type": "string", "description": "2 sentences: what happened in this part, for writing the next part"},
        "description": {"type": "string", "description": "2-3 plain sentences for YouTube search: what this scary story is about in words people search (e.g. scary story, creepy neighbour, faceless man), says it is fiction, ends with a question for the comments"},
        "hashtags": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["series_name", "premise", "characters_look", "topic", "title", "on_screen_hook", "hook",
                 "script", "highlight_words", "scene_prompts", "part_summary", "description", "hashtags"],
}

SYSTEM = """You write COMPLETE spooky stories for a faceless YouTube Shorts channel. Each Short \
is one whole story with a beginning, a middle and a shocking twist ending (45-52 seconds spoken, \
110-125 words). No parts, no "to be continued": the viewer gets the full story in one video.

Setting: a blocky toy-like town (houses with porches, a school, a classroom, a park, a forest \
edge, a corner shop, a sleepover, a camp). A creepy creature or mystery (e.g. a very tall \
faceless figure, a neighbour who is not what they seem, a door that should not be there). \
Original characters only. Never mention any video game, brand or platform.

Rules:
1. HOOK (0-1.5s, 3-7 words): the first sentence drops the viewer straight into danger or a mystery.
2. TWIST by second 5-8: a detail that makes it worse than the viewer thought.
3. Short spoken sentences, 4-12 words. First person, vivid sounds and details. One new creepy \
detail every 2-3 sentences. Include other characters (friends, siblings, neighbours).
4. ENDING: a clear, shocking twist that finishes the story in the last 1-2 sentences, ideally one \
that makes viewers replay it. Never leave it unfinished.
5. Creepy, not gory: no blood, violence details or self-harm. Safe for teens.
6. Plain ASCII, no stage directions, emojis or hashtags in the script (it is read aloud). \
Never say "follow", "like", "subscribe", "part" or "to be continued"."""


def load_series() -> dict:
    if SERIES_FILE.exists():
        return json.loads(SERIES_FILE.read_text())
    return {"current": None, "finished": []}


def save_series(state: dict) -> None:
    config.DATA_DIR.mkdir(exist_ok=True)
    SERIES_FILE.write_text(json.dumps(state, indent=2) + "\n")


def write_part(state: dict) -> dict:
    """Write one complete story (Ameer, 2026-12-02: no more numbered parts)."""
    old = ", ".join(x["name"] for x in state.get("finished", [])[-40:]) or "(none)"
    prompt = (f"Write a NEW complete story (different idea from these earlier ones: {old}). Invent its "
              "name and how the characters look, then write the whole story with a twist ending. "
              "Title: under 60 characters, searchable and scary, no 'Part'.")
    data = gemini_json(SYSTEM, [{"text": prompt}], SCHEMA, label="story written")
    data["part"], data["finale"] = 1, True  # one-video story: recorded straight into "finished"
    data["title"] = re.sub(r"\s*\(?part\s*\d+\)?", "", data["title"], flags=re.I).strip()
    data["hashtags"] = [h if h.startswith("#") else f"#{h}" for h in data["hashtags"]][:5]
    # the generic footage pipeline expects these
    data["footage_queries"] = ["haunted house night", "dark forest", "foggy street night"]
    return data


def part_links(state: dict, part: int) -> str:
    """Links to Part 1 and the previous part, for the description (viewers binge the series)."""
    cur = state.get("current")
    if not cur or part <= 1:
        return ""
    ids = cur.get("videos", [])
    lines = []
    if ids and ids[0]:
        lines.append(f"Start from Part 1: https://youtube.com/shorts/{ids[0]}")
    if len(ids) >= 2 and ids[-1] and part - 1 > 1:
        lines.append(f"Previous part (Part {part - 1}): https://youtube.com/shorts/{ids[-1]}")
    return "\n".join(lines)


def record_part(state: dict, s: dict, video_id: str | None) -> None:
    """Call after a part is posted."""
    cur = state.get("current")
    if not cur or s["part"] == 1:
        cur = {"name": s["series_name"], "premise": s["premise"], "characters_look": s["characters_look"],
               "parts": [], "videos": []}
    cur["parts"].append(s["part_summary"])
    cur["videos"].append(video_id)
    if s["finale"]:
        state.setdefault("finished", []).append({"name": cur["name"], "videos": cur["videos"]})
        state["current"] = None
    else:
        state["current"] = cur


# ---- scene pictures -------------------------------------------------------------------------

def _gemini_image(prompt: str, path: Path) -> bool:
    if not os.getenv("GEMINI_API_KEY"):
        return False
    for model in [m.strip() for m in os.getenv(
            "GEMINI_IMAGE_MODEL", "gemini-2.5-flash-image,gemini-2.0-flash-preview-image-generation").split(",")]:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        body = {"contents": [{"parts": [{"text": f"Generate a vertical 9:16 image. {prompt}"}]}],
                "generationConfig": {"responseModalities": ["TEXT", "IMAGE"]}}
        try:
            r = requests.post(url, json=body, timeout=120, headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]})
        except requests.RequestException:
            continue
        if r.status_code != 200:
            print(f"      gemini image {model}: {r.status_code}")
            continue
        for p in r.json().get("candidates", [{}])[0].get("content", {}).get("parts", []):
            if "inlineData" in p:
                path.write_bytes(base64.b64decode(p["inlineData"]["data"]))
                return True
    return False


def _pollinations(prompt: str, path: Path, seed: int) -> bool:
    url = ("https://image.pollinations.ai/prompt/" + urllib.parse.quote(prompt) +
           f"?width=1080&height=1920&seed={seed}&nologo=true&model=flux")
    for attempt in range(3):
        time.sleep(16)  # the free tier allows about one picture every 15 seconds
        try:
            r = requests.get(url, timeout=90)
            if r.status_code == 200 and r.headers.get("content-type", "").startswith("image") and len(r.content) > 20000:
                path.write_bytes(r.content)
                return True
            print(f"      pollinations {r.status_code}")
        except requests.RequestException as e:
            print(f"      pollinations error: {type(e).__name__}")
        time.sleep(20 * (attempt + 1))
    return False


def make_scenes(s: dict, folder: Path) -> list[Path]:
    folder.mkdir(parents=True, exist_ok=True)
    seed = random.randint(1, 10**6)
    use_gemini = True
    scenes = []
    deadline = time.time() + IMAGE_BUDGET
    for k, scene in enumerate(s["scene_prompts"][:12]):
        if time.time() > deadline:
            print(f"    picture time budget used up after {k} scenes")
            break
        prompt = f"{STYLE}. Scene: {scene}. Characters: {s['characters_look']}"
        path = folder / f"scene_{k:02d}.png"
        ok = use_gemini and _gemini_image(prompt, path)
        if not ok:
            use_gemini = False  # free image quota is gone (or not on this key): stop asking
            ok = _pollinations(prompt, path, seed + k)
        if ok:
            scenes.append(path)
            print(f"    scene {k + 1}: ok")
        else:
            print(f"    scene {k + 1}: no picture")
    if len(scenes) < 4:
        raise ScenesFailed(f"only {len(scenes)} scene pictures could be made")
    return scenes
