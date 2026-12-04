"""Write one short TikTok script for AscendLab (Gemini free tier), then check it for claims."""
import json
import random
import re

from shorts.script import _gemini_schema, gemini_json  # noqa: F401 (_gemini_schema used by main)

from . import brand

SCHEMA = {
    "type": "object",
    "properties": {
        "topic": {"type": "string", "description": "Short label for this idea, used to avoid repeats"},
        "on_screen_hook": {"type": "string", "description": "2-5 punchy words shown huge for the first 2 seconds, works on mute"},
        "script": {"type": "string", "description": "The whole voiceover, 26-38 words (10-15 seconds). The first sentence is the spoken hook (3-7 words)"},
        "highlight_words": {"type": "array", "items": {"type": "string"}, "description": "3-6 single key words from the script to colour"},
        "end_line": {"type": "string", "description": "2-5 word line for the end card under the brand name, e.g. 'Max your skin.'"},
        "caption": {"type": "string", "description": "TikTok caption: one short line with a question or tip, then 'Shop at ascendlab.co.za (link in bio)'. No hashtags here"},
        "hashtags": {"type": "array", "items": {"type": "string"}, "description": "5-7 hashtags, mix of broad (#skincare) and SA/niche (#skincaresouthafrica, #ghkcu)"},
        "footage_queries": {"type": "array", "items": {"type": "string"},
                            "description": "5-6 stock video search terms (1-3 words) of objects and textures only, in script order: serum drops, droppers, cream swirls, water mist, eye patches on a tray, rosemary, scalp massage. Never faces close-up, never before/after, never brands"},
    },
    "required": ["topic", "on_screen_hook", "script", "highlight_words", "end_line", "caption",
                 "hashtags", "footage_queries"],
}

SYSTEM = f"""You write 10-17 second TikTok voiceovers for {brand.BRAND} ({brand.SITE}), a South African \
online store selling peptide skincare, haircare and wellness gummies to 18-35 year olds into glow-ups and \
self-improvement. The brand voice is bold, calm and honest: "Real ingredients. Real routine. No miracles."

Rules that keep the brand safe (South African and TikTok ad rules):
- Cosmetic wording only: "smoother-looking", "fresher-looking", "fuller-looking hair", "hydrated", "glow". \
Never say a product treats, cures, heals, prevents or fixes anything, never mention any skin, hair or \
health condition, never "proven", "guaranteed", "miracle", "overnight", "permanent", never doctors.
- No before-and-after promises and no promised results. If you talk about results, say they take \
weeks of daily use and vary from person to person.
- Supplements (gummies): no health or body claims at all. Only that they are part of a daily routine \
and easy to take. They are not medicines.
- Facts: use ONLY the fact sheet below. Never invent numbers, studies, prices, discounts or stock levels.

Fact sheet:
{brand.FACT_SHEET}
Hooks decide everything: most people swipe within 2 seconds. The hook (spoken and on screen) must create \
tension or curiosity with something concrete and a little surprising, never a plain question like "What is X?". \
Good examples (don't copy them word for word): "Your serum should be blue.", "Salmon DNA. On your face.", \
"Stop putting retinol on in the morning.", "Your under-eyes are telling on you.", "This is why your scalp \
routine isn't working.", "POV: 7am lecture, 4 hours of sleep.". The on-screen hook can differ from the spoken one \
but must make the same promise.

Structure: hook sentence first (3-7 words, no greeting, no "did you know"), then 2-4 short punchy \
sentences, then a closing line that names the product. Plain spoken English, a South African viewer, \
"you". Never say "link in bio", "follow" or "like". Plain ASCII punctuation, no emojis, no hashtags in \
the script; write numbers as words where they are read aloud ("ten minutes")."""

CHECK_SCHEMA = {
    "type": "object",
    "properties": {"problems": {"type": "array", "items": {"type": "string"}}},
    "required": ["problems"],
}

CHECK_SYSTEM = """You check short skincare ads for a South African cosmetics store before they are posted. \
List every problem: a medical or health claim (treats, cures, heals, prevents, fixes a condition), a \
promised result or before-and-after, a supplement health claim, a fact that is wrong or not in the \
provided fact sheet, an invented price, discount or number, anything misleading, or a sentence that is \
odd, confusing or would sound strange to a viewer (for example advice nobody would follow). Cosmetic wording like \
"smoother-looking" or "hydrated" is fine. Return an empty list if it is fine."""


def banned_hits(text: str) -> list[str]:
    low = text.lower()
    return [w for w in brand.BANNED if re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", low)]


def _clean(data: dict) -> dict:
    tags = [h.strip().replace(" ", "") for h in data.get("hashtags", []) if h.strip()]
    data["hashtags"] = [h if h.startswith("#") else f"#{h}" for h in tags][:7]
    data["script"] = data["script"].replace("’", "'").replace("—", ", ").strip()
    return data


def check(data: dict, product: dict) -> list[str]:
    text = " ".join([data["script"], data["on_screen_hook"], data["end_line"], data["caption"]])
    problems = [f"banned word: {w}" for w in banned_hits(text)]
    words = len(data["script"].split())
    if not 22 <= words <= 44:
        problems.append(f"script is {words} words, needs 26-38")
    r = gemini_json(CHECK_SYSTEM, [{"text": f"Fact sheet:\n{brand.FACT_SHEET}\nProduct: {product['name']}\n\n"
                                            f"Ad:\n{json.dumps({k: data[k] for k in ('on_screen_hook', 'script', 'end_line', 'caption')})}"}],
                    CHECK_SCHEMA, temperature=0.1, label="claims checked")
    return problems + list(r.get("problems", []))


def write(product_key: str, angle: str, recent_topics: list[str]) -> dict:
    p = brand.PRODUCTS[product_key]
    avoid = "\n".join(f"- {t}" for t in recent_topics[-60:]) or "- (none yet)"
    info = (f"Product: {p['name']} (say it as '{p['short']}'). Shop tagline: \"{p['tagline']}\". "
            f"Area: {p['area']}. Key ingredients named on the shop: {', '.join(p['ingredients']) or 'none listed, do not name any'}. "
            f"How it's used: {p['use']}." + (" This is a supplement: no health claims." if p.get("supplement") else ""))
    prompt = (f"{info}\n\nVideo idea: {brand.ANGLES[angle]}.\n\nAlready posted (don't repeat):\n{avoid}\n\n"
              f"Hook style: {random.choice(['a bold statement', 'a question', 'a myth to bust', 'POV:', 'a stop-scrolling warning about a habit'])}. "
              "Write the next video.")
    data = _clean(gemini_json(SYSTEM, [{"text": prompt}], SCHEMA, temperature=1.0, label="TikTok script written"))
    for attempt in range(2):
        problems = check(data, p)
        if not problems:
            return data
        print(f"    claims check: {problems}")
        fix = (prompt + "\n\nYour last draft:\n" + json.dumps(data) + "\n\nIt broke these rules:\n"
               + "\n".join(f"- {x}" for x in problems) + "\nRewrite it so it breaks none of them.")
        data = _clean(gemini_json(SYSTEM, [{"text": fix}], SCHEMA, temperature=0.7, label="TikTok script rewritten"))
    problems = check(data, p)
    if problems:
        raise RuntimeError(f"script failed the claims check: {problems}")
    return data
