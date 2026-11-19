"""Step 1: ask Claude to write a fresh, original Short script."""
import json

import anthropic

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
- Facts must be true and checkable. If unsure about a detail, leave it out.
- Vary structure, angle and tone between videos so the channel never feels like a template.
- End with a punchy last line or a question that invites a comment. Do not beg for likes.
- No emojis, hashtags or stage directions inside the script itself; it is read aloud."""


def write_script(recent_topics: list[str]) -> dict:
    niche = config.NICHES[config.NICHE]
    avoid = "\n".join(f"- {t}" for t in recent_topics[-150:]) or "- (none yet)"
    prompt = (
        f"Channel niche: {niche['description']}.\n\n"
        f"Topics already covered (do NOT repeat these or close variations):\n{avoid}\n\n"
        "Pick a new topic and write the next Short."
    )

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
    data = json.loads(text)
    data["hashtags"] = [h if h.startswith("#") else f"#{h}" for h in data["hashtags"]][:5]
    return data
