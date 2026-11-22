"""Step 1: write a fresh, original Short script.

Uses Claude when ANTHROPIC_API_KEY is set. Otherwise it uses Google's Gemini
free tier (GEMINI_API_KEY from https://aistudio.google.com/apikey).
"""
import json
import os
import random
import time

import requests

from . import config

HOOK_STYLES = [
    "a shocking claim that sounds impossible but is true",
    "a direct question the viewer can't answer yet",
    "'You have been doing X wrong your whole life' style correction",
    "a countdown tease ('3 things... the last one is insane')",
    "a 'stop scrolling' warning tied to something the viewer has or does",
    "a tiny story that starts mid-action",
    "a comparison that breaks intuition ('X is older than Y')",
    "a myth the viewer believes, about to be destroyed",
]

SCHEMA = {
    "type": "object",
    "properties": {
        "topic": {"type": "string", "description": "Short label for the topic, used to avoid repeats"},
        "title": {"type": "string", "description": "YouTube title, under 60 characters, creates curiosity without lying"},
        "on_screen_hook": {"type": "string", "description": "2-5 punchy words shown huge on screen for the first 2 seconds, ALL CAPS"},
        "hook": {"type": "string", "description": "First spoken sentence, 4-10 words, stops the scroll in under 2 seconds"},
        "script": {"type": "string", "description": "Full voiceover starting with the hook, 70-95 words"},
        "highlight_words": {"type": "array", "items": {"type": "string"},
                            "description": "6-12 single key words from the script to colour in the captions (numbers, surprising nouns)"},
        "description": {"type": "string", "description": "1-2 sentence YouTube description ending with a question"},
        "hashtags": {"type": "array", "items": {"type": "string"}},
        "footage_queries": {
            "type": "array",
            "items": {"type": "string"},
            "description": "10-12 stock photo/video search terms (1-3 words) matching the script in order. Use concrete, photographable things a stock site really has (e.g. 'medieval castle', 'moth closeup', 'server room'), never abstract ideas, names of people, brands or games. Prefer colourful, striking visuals",
        },
    },
    "required": ["topic", "title", "on_screen_hook", "hook", "script", "highlight_words",
                 "description", "hashtags", "footage_queries"],
    "additionalProperties": False,
}

SYSTEM = """You write scripts for a faceless YouTube Shorts channel that lives or dies on \
retention: viewers decide in 1-2 seconds whether to keep watching, and Shorts that get \
watched to the end (and replayed) get pushed to more people. Every video must also be \
original, true and worth watching, because YouTube demonetizes repetitive or misleading channels.

Structure (about 25-35 seconds spoken):
1. HOOK (first sentence, 4-10 words): the most surprising thing first. No intro, no \
"did you know", no "hey guys", no greeting, no setup. Start mid-idea.
2. OPEN LOOP (within 5 seconds): tease something you only reveal at the end, e.g. \
"but that's not even the weird part".
3. BODY: 3-5 rapid beats. Each sentence 4-12 words. Every 2-3 sentences add a new twist, \
number or vivid image so attention never drops. Talk to the viewer as "you".
4. PAYOFF: close the open loop with the most surprising detail.
5. LOOP ENDING: the last sentence must flow naturally back into the first sentence, so \
when the Short replays it sounds continuous. Never say "follow", "like" or "subscribe".

Style: spoken, plain words, high energy, confident. Use specific numbers. Facts must be \
true and checkable; if unsure about a detail, leave it out. Vary hooks, angles and \
structure so the channel never feels like a template. Use plain ASCII punctuation only \
(no curly quotes, emojis, hashtags or stage directions in the script; it is read aloud)."""


def _ask_claude(prompt: str) -> dict:
    import anthropic

    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
    response = client.beta.messages.create(
        model=config.CLAUDE_MODEL,
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        system=SYSTEM,
        output_config={"effort": "medium", "format": {"type": "json_schema", "schema": SCHEMA}},
        messages=[{"role": "user", "content": prompt}],
    )
    if response.stop_reason == "refusal":
        raise RuntimeError("Claude declined to write this script; the next run will try a new topic.")
    text = next(b.text for b in response.content if b.type == "text")
    return json.loads(text)


def _gemini_schema(schema: dict) -> dict:
    """Gemini accepts an OpenAPI-style subset: drop fields it doesn't know."""
    out = {k: v for k, v in schema.items() if k in ("type", "properties", "items", "required", "description")}
    if "properties" in out:
        out["properties"] = {k: _gemini_schema(v) for k, v in out["properties"].items()}
    if "items" in out:
        out["items"] = _gemini_schema(out["items"])
    return out


def gemini_json(system: str, parts: list[dict], schema: dict, temperature: float = 1.0,
                label: str = "script written") -> dict:
    """Ask Gemini for JSON matching `schema`. Free tier models are sometimes busy
    (503) or rate limited (429), so we retry with a pause and then try the backup models."""
    body = {
        "systemInstruction": {"parts": [{"text": system}]},
        "contents": [{"role": "user", "parts": parts}],
        "generationConfig": {"responseMimeType": "application/json",
                             "responseSchema": _gemini_schema(schema), "temperature": temperature},
    }
    last = ""
    for model in config.GEMINI_MODELS:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        for attempt in range(3):
            try:
                r = requests.post(url, timeout=300, json=body,
                                  headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]})
            except requests.RequestException as e:
                last = str(e)
                time.sleep(10 * (attempt + 1))
                continue
            if r.status_code == 200:
                parts_out = r.json()["candidates"][0]["content"]["parts"]
                print(f"    ({label} by {model})")
                return json.loads("".join(p.get("text", "") for p in parts_out))
            last = f"{model} {r.status_code}: {r.text[:300]}"
            if r.status_code in (429, 500, 503, 504):
                time.sleep(15 * (attempt + 1))
                continue
            break  # e.g. 404 model not found: try the next model
    raise RuntimeError(f"Gemini error {last}")


def _ask_gemini(prompt: str) -> dict:
    return gemini_json(SYSTEM, [{"text": prompt}], SCHEMA)


def write_script(recent_topics: list[str]) -> dict:
    niche = config.NICHES[config.NICHE]
    avoid = "\n".join(f"- {t}" for t in recent_topics[-150:]) or "- (none yet)"
    prompt = (
        f"Channel niche: {niche['description']}.\n\n"
        f"Topics already covered (do NOT repeat these or close variations):\n{avoid}\n\n"
        f"Hook style for this one: {random.choice(HOOK_STYLES)}.\n"
        "Pick a new, genuinely surprising topic and write the next Short."
    )
    if os.getenv("ANTHROPIC_API_KEY"):
        data = _ask_claude(prompt)
    elif os.getenv("GEMINI_API_KEY"):
        data = _ask_gemini(prompt)
    else:
        raise RuntimeError("No script writer: add an ANTHROPIC_API_KEY or GEMINI_API_KEY secret.")
    data["hashtags"] = [h if h.startswith("#") else f"#{h}" for h in data["hashtags"]][:5]
    return data
