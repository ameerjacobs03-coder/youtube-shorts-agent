"""All the settings you might want to change live here.

You can also override most of them with environment variables (handy in
GitHub Actions) without editing this file.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "output"
HISTORY_FILE = DATA_DIR / "history.json"

# ---- Channel niche -------------------------------------------------------
# One of the keys in NICHES below. Change it here or set the NICHE variable.
NICHE = os.getenv("NICHE", "facts")

NICHES = {
    "facts": {
        "description": "surprising, true 'did you know' facts about science, history, "
        "animals, space, the human body and the world",
        "tags": ["facts", "did you know", "interesting facts", "shorts"],
        "footage_hint": "nature, space, city, science, animals",
        "voice": "en-US-AndrewNeural",
    },
    "stories": {
        "description": "short original fictional stories with a hook in the first line "
        "and a twist ending (clearly fiction, never presented as real events)",
        "tags": ["story", "short story", "plot twist", "shorts"],
        "footage_hint": "moody, rain, night city, forest, road",
        "voice": "en-US-ChristopherNeural",
    },
    "motivation": {
        "description": "motivational mini talks with one concrete idea or lesson, "
        "not generic quotes",
        "tags": ["motivation", "self improvement", "discipline", "shorts"],
        "footage_hint": "sunrise, running, mountains, gym, ocean",
        "voice": "en-US-GuyNeural",
    },
    "tips": {
        "description": "quick, practical money, habit and productivity tips that a "
        "viewer can use today (general info, not personal financial advice)",
        "tags": ["money tips", "life hacks", "productivity", "shorts"],
        "footage_hint": "office, laptop, coffee, city, desk",
        "voice": "en-US-AriaNeural",
    },
}

# ---- Script writing (Claude, or Gemini's free tier) ----------------------------------------------
CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-opus-5-5")
# Free alternative, used only when there is no ANTHROPIC_API_KEY
GEMINI_MODELS = [m.strip() for m in os.getenv(
    "GEMINI_MODEL", "gemini-flash-latest,gemini-2.5-flash,gemini-flash-lite-latest").split(",") if m.strip()]

# ---- Voice (edge-tts, free) -----------------------------------------------
VOICE = os.getenv("VOICE") or NICHES.get(NICHE, NICHES["facts"])["voice"]
VOICE_RATE = os.getenv("VOICE_RATE", "+12%")  # a little faster feels more "Shorts"

# ---- Video ----------------------------------------------------------------
WIDTH, HEIGHT = 1080, 1920  # 9:16 vertical
FPS = 30
MAX_SECONDS = 58  # hard cap; scripts aim for 25-35s because short Shorts get rewatched
WHOOSH = os.getenv("WHOOSH", "true").lower() == "true"  # soft whoosh sound on every cut

# ---- YouTube --------------------------------------------------------------
# "public", "unlisted" or "private". Start with "private" to check a few first.
PRIVACY = os.getenv("PRIVACY", "public")
CATEGORY_ID = os.getenv("CATEGORY_ID", "27")  # 27 = Education, 22 = People & Blogs
# Synthetic voice + stock footage of real scenes: we tick YouTube's "altered or
# synthetic content" box to be safe. Set to "false" only if you are sure.
DECLARE_SYNTHETIC = os.getenv("DECLARE_SYNTHETIC", "true").lower() == "true"
