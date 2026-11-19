"""Step 1: write a fresh, original Short script.

Uses Claude when ANTHROPIC_API_KEY is set. Otherwise it uses Google's Gemini
free tier (GEMINI_API_KEY from https://aistudio.google.com/apikey).
"""
import json
import os
import time

import requests

from . import config

SCHEMA = {
    "type": "object",
    "properties": {
        "topic": {"type": "string", "description": "Short label for the topic, used to avoid repeats"},
        "title": {"type": "string", "description": "YouTube title, under 70 characters, no clickbait lies"},
        "hook": {"type": "string", "description": "First sentence, under 12 words, makes people stop scrolling"},
        "script": {"type": "string", "description": "Full voiceover including the hook, 110-140 words"},
        "description": {"type": "string", "description": "2-3 sentence YouTube description"},
        "hashtags": {"type": "array", "items": {"type": "string"}},
        "footage_queries": {
            "type": "array",
            "items": {"type": "string"},
            "description": "4-6 short stock-footage search terms (2-3 words each) matching the script in order",
        },
    },
    "required": ["topic", "title", "hook", "script", "description", "hashtags", "footage_queries"],
    "additionalProperties": False,
}

SYSTEM = """You write scripts for a faceless YouTube Shorts channel. Every video must be \
original, accurate and worth watching on its own, because YouTube demonetizes channels \
that post repetitive, mass-produced or misleading content.

Rules:
- Open with a hook that creates curiosity in under 3 seconds. No "Hey guys", no intros.
- One clear idea per video. Short spoken sentences. Plain words. 110-140 words total.
- Use plain ASCII punctuation only (no curly quotes or special symbols).
- Facts must be true and checkable. If unsure about a detail, leave it out.
- Vary structure, angle and tone between videos so the channel never feels like a template.
- End with a punchy last line or a question that invites a comment. Do not beg for likes.
- No emojis, hashtags or stage directions inside the script itself; it is read aloud."""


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


def _ask_gemini(prompt: str) -> dict:
    """Free tier models are sometimes busy (503) or rate limited (429), so we
    retry with a pause and then try the backup models."""
    body = {
        "systemInstruction": {"parts": [{"text": SYSTEM}]},
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"responseMimeType": "application/json",
                             "responseSchema": _gemini_schema(SCHEMA), "temperature": 1.0},
    }
    last = ""
    for model in config.GEMINI_MODELS:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        for attempt in range(3):
            try:
                r = requests.post(url, timeout=120, json=body,
                                  headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]})
            except requests.RequestException as e:
                last = str(e)
                time.sleep(10 * (attempt + 1))
                continue
            if r.status_code == 200:
                parts = r.json()["candidates"][0]["content"]["parts"]
                print(f"    (script written by {model})")
                return json.loads("".join(p.get("text", "") for p in parts))
            last = f"{model} {r.status_code}: {r.text[:300]}"
            if r.status_code in (429, 500, 503, 504):
                time.sleep(15 * (attempt + 1))
                continue
            break  # e.g. 404 model not found: try the next model
    raise RuntimeError(f"Gemini error {last}")


def write_script(recent_topics: list[str]) -> dict:
    niche = config.NICHES[config.NICHE]
    avoid = "\n".join(f"- {t}" for t in recent_topics[-150:]) or "- (none yet)"
    prompt = (
        f"Channel niche: {niche['description']}.\n\n"
        f"Topics already covered (do NOT repeat these or close variations):\n{avoid}\n\n"
        "Pick a new topic and write the next Short."
    )
    if os.getenv("ANTHROPIC_API_KEY"):
        data = _ask_claude(prompt)
    elif os.getenv("GEMINI_API_KEY"):
        data = _ask_gemini(prompt)
    else:
        raise RuntimeError("No script writer: add an ANTHROPIC_API_KEY or GEMINI_API_KEY secret.")
    data["hashtags"] = [h if h.startswith("#") else f"#{h}" for h in data["hashtags"]][:5]
    return data
