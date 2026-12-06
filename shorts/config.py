"""All the settings you might want to change live here.

You can also override most of them with environment variables (handy in
GitHub Actions) without editing this file.
"""
import os
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "output"
HISTORY_FILE = DATA_DIR / "history.json"

# ---- Channel niche -------------------------------------------------------
# One of the keys in NICHES below, or "mix" to rotate through MIX (one per run).
# Since 2026-11-30 the channel has one identity: scary stories and dark facts. MIX holds only the
# "dark facts" categories (the strange, eerie and unexplained side of the real world).
# Change it here or set the NICHE / MIX repo variables.
NICHE = os.getenv("NICHE", "mix")
STORIES_PER_DAY = int(os.getenv("STORIES_PER_DAY", "0"))  # AI-picture scary stories: replaced by blocky Shorts (Ameer 2026-12-04)
PETS_PER_DAY = int(os.getenv("PETS_PER_DAY", "0"))  # pet trial ended 2026-12-04 (Ameer: 2 facts + 2 gaming + 2 blocky)
BLOCKY_PER_DAY = int(os.getenv("BLOCKY_PER_DAY", "4"))  # Ameer 2026-12-06: 4 blocky + 1 fact + 1 gaming a day until he says stop
# one-day blocky counts, "YYYYMMDD:N,..." (UTC date). Ameer 2026-12-06: all 4 queued blocky + 1 fact + 1 gaming today
BLOCKY_DAYS = dict(x.split(":") for x in os.getenv("BLOCKY_DAYS", "").split(",") if ":" in x)
BLOCKY_PER_DAY = int(BLOCKY_DAYS.get(datetime.now(timezone.utc).strftime("%Y%m%d"), BLOCKY_PER_DAY))  # ready-made blocky story Shorts from the queue (see blocky.py)
BLOCKY_RELEASE = os.getenv("BLOCKY_RELEASE", "blocky-queue")  # GitHub release whose assets are the queue
# Categories with a Short over 200 views (Studio, 4 Dec; Ameer: lean to those):
# stats.niche_weights() picks the ones with more views more often.
MIX = [n.strip() for n in os.getenv("MIX", "facts,gaming").split(",") if n.strip()]

NICHES = {
    "facts": {
        "label": "Did you know?",
        "description": "surprising, true 'did you know' facts about science, history, "
        "animals, space, the human body and the world",
        "tags": ["facts", "did you know", "interesting facts", "shorts"],
        "footage_hint": "nature, space, city, science, animals",
        "voice": "en-US-AndrewNeural",
    },
    "gaming": {
        "label": "Gaming fact",
        "description": "mind-blowing facts about video games, gaming history, hidden secrets, "
        "record-breaking players and the Grand Theft Auto series (GTA 6 included). Only state "
        "facts you are sure of; for GTA 6 avoid rumours, leaks or release dates you can't "
        "confirm, and prefer verified series history and well-known official details",
        "tags": ["gaming", "gaming facts", "video games", "gta 6", "shorts"],
        "footage_hint": "neon city night, car night drive, gaming controller, arcade, gamer screen",
        "voice": "en-US-AndrewNeural",
    },
    "tech": {
        "label": "Tech fact",
        "description": "mind-blowing technology facts: phones, the internet, AI, space tech, "
        "inventions and how everyday devices secretly work",
        "tags": ["tech", "technology", "tech facts", "science", "shorts"],
        "footage_hint": "circuit board, server room, smartphone, data center, robot",
        "voice": "en-US-AndrewNeural",
    },
    "survival": {
        "label": "Survival tip",
        "description": "fascinating survival facts and widely accepted safety tips (wilderness, "
        "weather, animals, the human body under extreme conditions). Never give dangerous or "
        "unverified advice; phrase tips as 'experts recommend' and mention calling emergency "
        "services when relevant",
        "tags": ["survival", "survival tips", "wilderness", "nature facts", "shorts"],
        "footage_hint": "wilderness, forest, mountains, campfire, desert, storm",
        "voice": "en-US-GuyNeural",
    },
    "history": {
        "label": "History",
        "description": "jaw-dropping true history facts: strange events, ancient inventions, "
        "forgotten empires, odd laws and people who changed the world. Only well documented "
        "facts; say 'historians believe' when sources disagree",
        "tags": ["history", "history facts", "ancient history", "did you know", "shorts"],
        "footage_hint": "ancient ruins, castle, old map, pyramids, museum, old city",
        "voice": "en-US-ChristopherNeural",
    },
    "legends": {
        "label": "Old legend",
        "description": "famous old myths and legends from around the world (Atlantis, the Kraken, "
        "King Arthur, El Dorado, the Trojan Horse, Bigfoot, ghost ships and more) and the real history "
        "or science behind them. Always say clearly that it is a legend ('legend says', 'according to "
        "myth'), never present a myth as proven fact, and end with what is actually true or known",
        "tags": ["legends", "myths", "mythology", "history", "shorts"],
        "footage_hint": "ancient ruins, stormy sea, foggy forest, old castle, candlelight, ancient statue",
        "voice": "en-US-ChristopherNeural",
    },
    "space": {
        "label": "Space fact",
        "description": "mind-bending true facts about space: planets, black holes, stars, astronauts, "
        "real missions and the scale of the universe. Use numbers from NASA/ESA-level sources only",
        "tags": ["space", "space facts", "universe", "astronomy", "shorts"],
        "footage_hint": "galaxy, stars night sky, planet, rocket launch, nebula, moon",
        "voice": "en-US-AndrewNeural",
    },
    "ocean": {
        "label": "Ocean secret",
        "description": "creepy and amazing true facts about the ocean and deep sea: strange creatures, "
        "trenches, shipwrecks, waves and how little we have explored",
        "tags": ["ocean", "deep sea", "sea creatures", "ocean facts", "shorts"],
        "footage_hint": "deep ocean, jellyfish, underwater, coral reef, waves, shark",
        "voice": "en-US-GuyNeural",
    },
    "human_body": {
        "label": "Your body",
        "description": "surprising true facts about the human body and brain that the viewer can feel "
        "or test right now. Well-established science only, no medical advice",
        "tags": ["human body", "body facts", "brain facts", "science", "shorts"],
        "footage_hint": "human eye closeup, heartbeat, brain, running, dna, skin closeup",
        "voice": "en-US-AndrewNeural",
    },
    "pets": {
        "label": "Pet fact",
        "description": "surprising, true facts about pets people keep: cats, dogs, rabbits, horses, "
        "parrots and other pet birds, hamsters, guinea pigs, sugar gliders, fish, turtles. Only well "
        "documented facts (vets, studies); no health or feeding advice that could hurt a pet",
        "tags": ["pets", "pet facts", "cats", "dogs", "animals", "shorts"],
        "footage_hint": "cat, dog, puppy, kitten, rabbit, horse, parrot, hamster",
        "voice": "en-US-GuyNeural",
    },
    "animals": {
        "label": "Animal fact",
        "description": "unbelievable true animal facts: superpowers, weird behaviour, records and "
        "survival tricks. Well documented facts only",
        "tags": ["animals", "animal facts", "wildlife", "nature", "shorts"],
        "footage_hint": "wildlife, octopus, owl, lion, chameleon, insects macro",
        "voice": "en-US-GuyNeural",
    },
    "mysteries": {
        "label": "Unsolved",
        "description": "real unsolved mysteries and strange events from history and science (lost "
        "ships, strange signals, unexplained places). State what is known, label theories as "
        "theories, never claim it was aliens or ghosts, and keep it non-graphic",
        "tags": ["mystery", "unsolved mysteries", "creepy facts", "history", "shorts"],
        "footage_hint": "fog, abandoned building, night forest, old photograph, radio telescope, dark sea",
        "voice": "en-US-ChristopherNeural",
    },
    "claude_business": {
        "label": "AI for business",
        "description": "interesting, accurate facts about Claude, the AI assistant made by the "
        "company Anthropic, and how businesses use AI assistants like it. This channel is "
        "independent, not made by or linked to Anthropic: never imply endorsement, never mention "
        "prices, never invent numbers, customers, features or dates. Only use facts from this list "
        "(you can combine and explain them simply): Anthropic was founded in 2021 by former OpenAI "
        "researchers including siblings Dario and Daniela Amodei; Claude is named after Claude "
        "Shannon, the father of information theory (widely reported); Claude models come in "
        "families called Haiku (fast), Sonnet (balanced) and Opus (most capable); Claude was trained "
        "with a method Anthropic calls Constitutional AI, a written set of principles the model "
        "learns to follow; Claude can read very long inputs, hundreds of pages in one go, so teams "
        "use it to summarise contracts, reports and research; businesses use Claude for coding "
        "(including Claude Code, which works in a developer's terminal), customer support, writing, "
        "data analysis and document review; companies can reach Claude through Anthropic's API and "
        "through cloud platforms like Amazon Bedrock and Google Cloud Vertex AI; Anthropic created "
        "the Model Context Protocol (MCP) in 2024, an open standard for connecting AI to business "
        "tools and data; Anthropic is set up as a public benefit corporation. Frame each Short as a "
        "practical idea a business owner can use, plus one surprising fact",
        "tags": ["ai", "claude ai", "ai for business", "artificial intelligence", "shorts"],
        "footage_hint": "office team, laptop typing, data center, startup, coding screen, business meeting",
        "voice": "en-US-AndrewNeural",
    },
    "stories": {
        "label": "Story time",
        "description": "short original fictional stories with a hook in the first line "
        "and a twist ending (clearly fiction, never presented as real events)",
        "tags": ["story", "short story", "plot twist", "shorts"],
        "footage_hint": "moody, rain, night city, forest, road",
        "voice": "en-US-ChristopherNeural",
    },
    "blocky": {
        "label": "",
        "description": "ready-made blocky-character story Shorts from the queue (made on Ameer's PC)",
        "tags": ["animation", "story", "funny", "3d animation", "shorts"],
        "footage_hint": "",
        "voice": "en-US-ChristopherNeural",
    },
    "spooky_story": {
        "label": "Scary story",
        "description": "a numbered spooky story series told over AI-made blocky low-poly 3D scenes (fiction)",
        "tags": ["scary story", "horror story", "creepy", "story time", "shorts"],
        "footage_hint": "",
        "voice": "en-US-ChristopherNeural",
        "story": True,
    },
    "motivation": {
        "label": "Mindset",
        "description": "motivational mini talks with one concrete idea or lesson, "
        "not generic quotes",
        "tags": ["motivation", "self improvement", "discipline", "shorts"],
        "footage_hint": "sunrise, running, mountains, gym, ocean",
        "voice": "en-US-GuyNeural",
    },
    "tips": {
        "label": "Quick tip",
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
VOICE = os.getenv("VOICE") or NICHES.get(NICHE, NICHES["facts"])["voice"]  # updated per run by main.py
VOICE_RATE = os.getenv("VOICE_RATE", "+12%")  # a little faster feels more "Shorts"

# ---- Video ----------------------------------------------------------------
WIDTH, HEIGHT = 1080, 1920  # 9:16 vertical
FPS = 30
MAX_CLIPS = int(os.getenv("MAX_CLIPS", "12"))   # background videos per Short
MAX_PHOTOS = int(os.getenv("MAX_PHOTOS", "12"))  # background photos per Short
VIDEOS_PER_RUN = int(os.getenv("VIDEOS_PER_RUN", "6"))  # ~6 uploads/day fits the free YouTube quota
# ---- Reviewer (checks every Short before upload) --------------------------
REVIEW_ATTEMPTS = int(os.getenv("REVIEW_ATTEMPTS", "3"))  # tries per Short before giving up on it
EXTRA_SLOTS = int(os.getenv("EXTRA_SLOTS", "4"))  # extra Shorts to try so the daily target is still met
MIN_HOOK_SCORE = int(os.getenv("MIN_HOOK_SCORE", "6"))
MIN_RETENTION_SCORE = int(os.getenv("MIN_RETENTION_SCORE", "6"))
MAX_SECONDS = 58  # hard cap; scripts aim for 30-40s (the Shorts sweet spot) so they loop and get rewatched
FACT_CHECK = os.getenv("FACT_CHECK", "true").lower() == "true"  # separate fact-check pass before a fact Short is made
WHOOSH = os.getenv("WHOOSH", "true").lower() == "true"  # soft whoosh sound on every cut

# ---- YouTube --------------------------------------------------------------
# "public", "unlisted" or "private". Start with "private" to check a few first.
PRIVACY = os.getenv("PRIVACY", "public")
CATEGORY_ID = os.getenv("CATEGORY_ID", "27")  # 27 = Education, 22 = People & Blogs
# Synthetic voice + stock footage of real scenes: we tick YouTube's "altered or
# synthetic content" box to be safe. Set to "false" only if you are sure.
DECLARE_SYNTHETIC = os.getenv("DECLARE_SYNTHETIC", "true").lower() == "true"
