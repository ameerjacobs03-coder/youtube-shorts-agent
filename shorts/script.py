"""Step 1: write a fresh, original Short script.

Uses Claude when ANTHROPIC_API_KEY is set. Otherwise it uses Google's Gemini
free tier (GEMINI_API_KEY from https://aistudio.google.com/apikey).
"""
import json
import os
import random
import re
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
        "title": {"type": "string", "description": "YouTube title under 70 characters, written like something people type into search (name the concrete thing: place, creature, event, number), plus curiosity. No clickbait lies, no ALL CAPS, no emojis"},
        "on_screen_hook": {"type": "string", "description": "3-5 punchy words shown huge on screen from the very first frame, ALL CAPS. Must work on mute and promise the payoff"},
        "hook": {"type": "string", "description": "First spoken sentence, 3-7 words, said in under 1.5 seconds: the most surprising claim, no setup"},
        "script": {"type": "string", "description": "Full voiceover starting with the hook, 75-100 words (30-40 seconds)"},
        "highlight_words": {"type": "array", "items": {"type": "string"},
                            "description": "6-12 single key words from the script to colour in the captions (numbers, surprising nouns)"},
        "description": {"type": "string", "description": "2-3 plain sentences for YouTube search: say what the Short is about using the words people would search for (the place, creature, event), then end with a question for the comments"},
        "hashtags": {"type": "array", "items": {"type": "string"}},
        "footage_queries": {
            "type": "array",
            "items": {"type": "string"},
            "description": "10-12 stock photo/video search terms (1-3 words) matching the script in order. The FIRST term must be the most eye-catching shot of the hook (the first frame is the thumbnail on the Shorts shelf). Use concrete, photographable things a stock site really has (e.g. 'medieval castle', 'moth closeup', 'server room'), never abstract ideas, names of people, brands or games. Prefer colourful, striking visuals",
        },
    },
    "required": ["topic", "title", "on_screen_hook", "hook", "script", "highlight_words",
                 "description", "hashtags", "footage_queries"],
    "additionalProperties": False,
}

SYSTEM = """You write scripts for a faceless YouTube Shorts channel about the surprising side of \
things people already know: games, the ocean, space, pets and animals, history, legends, the human \
body, survival and everyday tech. The narrator is always the same character: a confident storyteller \
who has dug through the records and tells the viewer what really happened and what is actually true. \
The tone fits the topic (a little ominous for mysteries and legends, playful wonder for pets and \
animals, punchy for games and tech). That point of view is what makes each Short original rather \
than a generic fact list, so every script must have a clear angle: why this is surprising, \
unsettling or misunderstood.

Shorts live or die in the first seconds: most viewers have never seen the channel, and YouTube \
only pushes a Short wider if that first test audience does not swipe away. Every video must also be \
true and worth watching, because YouTube demonetizes repetitive, generic or misleading channels.

Structure (30-40 seconds spoken, 75-100 words):
1. HOOK (0-1.5s, first sentence 3-7 words): the single most surprising claim or image. No intro, \
no "did you know", no "hey guys", no greeting, no setup. If the hook needs a setup sentence, the \
setup IS the hook: rewrite.
2. TWIST (by second 5-8, the 2nd or 3rd sentence): raise the stakes or flip what the viewer just \
assumed ("But that's not why they never came back."). This stops the second wave of swipes.
3. BODY: 2-4 rapid beats joined by "but" or "so", never "and then". Sentences of 4-12 words. A new \
number, name or vivid image every 2-3 sentences. Say the key search words out loud (the place, \
creature or event by name). Talk to the viewer as "you".
4. PAYOFF: deliver what the hook promised, including what is actually true or known.
5. LOOP ENDING: the last sentence leads straight back into the first sentence, so when the Short \
replays it sounds continuous. No "thanks for watching", never "follow", "like" or "subscribe".

Style: spoken, plain words, tense and confident, never gory. Use specific numbers. Facts must be \
true and checkable; if unsure about a detail, leave it out. Label legends as legends and theories \
as theories. Vary hooks and structure so the channel never feels like a template. Use plain ASCII \
punctuation only (no curly quotes, emojis, hashtags or stage directions; it is read aloud)."""

CHECK_SCHEMA = {
    "type": "object",
    "properties": {
        "problems": {"type": "array", "items": {"type": "string"},
                     "description": "Only claims that are clearly false, a myth stated as fact, or invented. Empty if nothing is clearly wrong."},
        "confidence": {"type": "integer", "description": "1-10: how sure you are that every factual claim in the script is true"},
    },
    "required": ["problems", "confidence"],
}

CHECK_SYSTEM = """You are a fact-checker for a YouTube Shorts channel. Flag ONLY claims that are \
clearly FALSE, a well-known myth stated as fact, or a made-up number/name/date. Do NOT flag: \
simplifications normal for a 40-second video, rounded numbers, the commonly accepted scientific \
view, debated details that the script doesn't overstate, or wording/precision nitpicks. A legend \
is fine if told as a legend; a theory if called a theory. If nothing is clearly false, return an \
empty list. Be honest and practical: most well-known facts are fine.

BE STRICT WITH THE TITLE (Ameer had to delete Shorts for this, Dec 2026): read the title literally, \
as a viewer would, and flag it if it is false or overstated even when the script is accurate. \
Examples that must be flagged: "You stop blinking at screens" (you blink less, not never), \
"You can beat Mario 64 without moving" (the real challenge is without pressing A), \
"You have been drawing with gemstones" (graphite is not a gemstone). Absolute words like \
never/always/stop/every/only/without in a title need the fact to be literally true."""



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


def fact_check(s: dict) -> list[str]:
    """Separate, sceptical pass with its own prompt (not the writer's). Returns problems, empty = OK."""
    if not config.FACT_CHECK or not os.getenv("GEMINI_API_KEY"):
        return []
    try:
        r = gemini_json(CHECK_SYSTEM, [{"text": f"Title: {s['title']}\nScript:\n{s['script']}"}],
                        CHECK_SCHEMA, temperature=0.1, label="fact-checked")
    except Exception as e:  # noqa: BLE001 - checker down: the video reviewer still checks facts later
        print(f"    (fact check unavailable: {e})")
        return []
    problems = list(r.get("problems", []))
    if r.get("confidence", 10) < 5 and not problems:
        problems.append(f"fact-checker only {r.get('confidence')}/10 sure")
    return problems


def revise_script(s: dict, problems: list[str]) -> dict:
    """Give the fact-checker's notes back to the writer: fix or drop every flagged claim."""
    prompt = ("Here is a Short script that failed a strict fact check:\n"
              f"{json.dumps({k: s[k] for k in SCHEMA['required'] if k in s})}\n\n"
              "Fact-checker's problems:\n" + "\n".join(f"- {x}" for x in problems) + "\n\n"
              "Rewrite it so every claim is accurate and well documented: correct wrong numbers, "
              "remove anything speculative or exaggerated (or clearly call it a theory), and make the "
              "title match the corrected facts. Keep the same topic, the strong hook and the length.")
    data = _ask_gemini(prompt)
    data["hashtags"] = [h if h.startswith("#") else f"#{h}" for h in data["hashtags"]][:5]
    return data


def _same(a: str, b: str) -> bool:
    import difflib
    a, b = a.lower().strip(), b.lower().strip()
    return bool(a) and bool(b) and difflib.SequenceMatcher(None, a, b).ratio() > 0.8


def write_script(recent_topics: list[str], winners: list[str] | None = None, old_titles: list[str] | None = None) -> dict:
    """Writes a Short, retrying when the title copies an earlier one (a best seller got re-posted on 5 Dec)."""
    taken = list(old_titles or []) + [re.sub(r" \(\d+ views\)$", "", w) for w in winners or []] + list(recent_topics)
    # the same subject (Nintendo, Pac-Man...) only once a week: Nintendo's age came back 3 times in 5-7 Dec
    used = {sub for t in recent_topics[-SUBJECT_WINDOW:] if (sub := _subject(t))}
    rejected: list[str] = []
    for _ in range(4):
        # tell the writer what it just wrote, or it repeats the same idea (Tetris 3x in a row on 16 Dec)
        data = _write_script_once(recent_topics + rejected, winners, sorted(used | {_subject(r) for r in rejected} - {""}))
        if any(_same(data.get("title", ""), t) or _same(data.get("topic", ""), t) for t in taken):
            print(f"    '{data.get('title')}' repeats an earlier Short, writing another")
        elif _subject(data.get("topic", "")) in used:
            print(f"    '{data.get('topic')}' is about a subject used this week, writing another")
        else:
            return data
        rejected += [data.get("topic", ""), data.get("title", "")]
    raise RuntimeError("the writer kept repeating earlier Shorts")


SUBJECT_WINDOW = 42  # about a week of Shorts
_GENERIC = {"the", "why", "how", "what", "when", "where", "a", "an", "if", "your", "you", "human", "every", "this"}


def _subject(topic: str) -> str:
    """Main named subject of a topic label: its first capitalised word, e.g. 'Nintendo', 'Pac-Man'."""
    words = (topic or "").split()
    if not words or not words[0][:1].isupper() or words[0].lower() in _GENERIC:
        return ""
    first = words[0].lower()
    return " ".join(w.lower() for w in words[:2]) if first in {"grand", "super", "call", "red", "the"} else first


def _write_script_once(recent_topics: list[str], winners: list[str] | None = None,
                       used_subjects: list[str] | None = None) -> dict:
    niche = config.NICHES[config.NICHE]
    avoid = "\n".join(f"- {t}" for t in recent_topics[-150:]) or "- (none yet)"
    best = ""
    if winners:
        best = ("Our best performing Shorts so far (learn what made their hooks and topics work; "
                "do NOT repeat them):\n" + "\n".join(f"- {t}" for t in winners) + "\n\n")
    prompt = (
        f"Channel niche: {niche['description']}.\n\n"
        + best +
        f"Topics already covered (do NOT repeat these or close variations):\n{avoid}\n\n"
        + (f"Subjects already used this week, pick a DIFFERENT subject (not these companies, games, people or "
           f"things): {', '.join(used_subjects)}\n\n" if used_subjects else "") +
        f"Hook style for this one: {random.choice(HOOK_STYLES)}.\n"
        "Pick a new, genuinely surprising topic about something viewers already know (a famous place, "
        "game, animal, planet, everyday thing) with a twist they don't. Titles that worked best for us: "
        "'You have been ... wrong', 'You can survive ...', 'How much does ... weigh?', '... is older than you think', "
        "'Where was ... actually ...?'. Write the next Short."
    )
    if os.getenv("ANTHROPIC_API_KEY"):
        data = _ask_claude(prompt)
    elif os.getenv("GEMINI_API_KEY"):
        data = _ask_gemini(prompt)
    else:
        raise RuntimeError("No script writer: add an ANTHROPIC_API_KEY or GEMINI_API_KEY secret.")
    data["hashtags"] = [h if h.startswith("#") else f"#{h}" for h in data["hashtags"]][:5]
    return data
