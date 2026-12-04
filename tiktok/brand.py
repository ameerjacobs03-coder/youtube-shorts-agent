"""Everything about the AscendLab brand that the TikTok robot needs.

Look (from ascendlab.co.za): dark slate background, cream text, bold Anton headings,
red buttons and a warm gold accent. The wording rules come from the site too: cosmetic
language only ("sharper-looking", "fuller-looking"), results vary, no medical claims.

Edit PRODUCTS when the shop changes. Image links are the shop's own product photos.
"""
SITE = "ascendlab.co.za"
BRAND = "AscendLab"

# colours as hex (RGB)
SLATE = "1F2933"
CREAM = "F7F5F1"
RED = "C8362C"
GOLD = "E9C46A"
STEEL = "9DB4CF"  # the light blue-grey "LAB" in the logo, lifted for a dark background

IMG = "https://ascendlab.co.za/img/"

PRODUCTS = {
    "ghk_cu_serum": {
        "name": "GHK-Cu Copper Peptide Serum", "short": "GHK-Cu Serum", "area": "skin",
        "tagline": "The peptide everyone's talking about.",
        "images": [IMG + "83553a9162.webp"],
        "ingredients": ["GHK-Cu (copper peptide)"],
        "use": "evening or morning after mist; not the same night as retinol if skin is sensitive",
        "footage": ["blue serum dropper", "serum drop macro", "skincare bottle", "blue liquid macro"],
    },
    "bounce_serum": {
        "name": "GHK-Cu + PDRN Bounce Ball Serum", "short": "Bounce Ball Serum", "area": "skin",
        "tagline": "Bounce-back skin in a bottle.",
        "images": [IMG + "e4284959cc.webp"],
        "ingredients": ["GHK-Cu (copper peptide)", "PDRN"],
        "use": "morning, after the mist",
        "footage": ["serum texture", "gel texture macro", "skincare dropper", "water droplets skin"],
    },
    "retinol_serum": {
        "name": "Retinol Glow Serum", "short": "Retinol Glow Serum", "area": "skin",
        "tagline": "Nightly retinol for smoother-looking skin.",
        "images": [IMG + "528d5d7727.webp"],
        "ingredients": ["retinol"],
        "use": "at night only, SPF every morning, start a few nights a week",
        "footage": ["night skincare", "serum dropper", "oil drop macro", "bathroom mirror night"],
    },
    "eye_patches": {
        "name": "PDRN Pink Caffeine Collagen Eye Patches", "short": "PDRN Eye Patches", "area": "eyes",
        "tagline": "Look like you slept 10 hours.",
        "images": [IMG + "c4311f5914.webp", IMG + "a1ccf4272e.webp"],
        "ingredients": ["PDRN", "caffeine", "collagen"],
        "use": "under the eyes in the morning, about 3 times a week",
        "footage": ["under eye patches", "eye patches", "pink gel", "morning coffee"],
    },
    "hydration_mist": {
        "name": "Multi-Quench Hydration Mist", "short": "Hydration Mist", "area": "skin",
        "tagline": "Instant hydration, anytime.",
        "images": [IMG + "bf001421bd.webp"],
        "ingredients": [],
        "use": "first step morning and night, and any time during the day",
        "footage": ["face mist spray", "water spray slow motion", "water mist", "water drops"],
    },
    "body_lotion": {
        "name": "Copper Peptide Body Lotion", "short": "Peptide Body Lotion", "area": "body",
        "tagline": "Your skin's peptide upgrade, head to toe.",
        "images": [IMG + "88e6825d12.webp"],
        "ingredients": ["copper peptides"],
        "use": "after a shower, head to toe",
        "footage": ["lotion texture", "cream swirl", "body lotion", "shower water"],
    },
    "stem_cell_scalp": {
        "name": "Stem Cell Scalp Serum", "short": "Stem Cell Scalp Serum", "area": "hair",
        "tagline": "Feed your roots.",
        "images": [IMG + "ba2d04153e.webp", IMG + "6e7929c70b.webp"],
        "ingredients": [],
        "use": "on the scalp at night, massage in",
        "footage": ["scalp massage", "hair dropper", "hair closeup", "brushing hair"],
    },
    "rosemary_root": {
        "name": "Rosemary Root Serum", "short": "Rosemary Root Serum", "area": "hair",
        "tagline": "Your daily scalp ritual.",
        "images": [IMG + "rosemary-studio.webp", IMG + "6e7929c70b.webp"],
        "ingredients": ["rosemary"],
        "use": "daily on the scalp, massage in",
        "footage": ["rosemary", "rosemary oil", "scalp massage", "hair closeup"],
    },
    "gummies": {
        "name": "AscendLab wellness gummies (collagen, glutathione, zinc, GHK-Cu)", "short": "Wellness Gummies",
        "area": "wellness", "tagline": "Max your health.",
        "images": [IMG + "e7191177b9.webp"],
        "ingredients": [],
        "use": "daily, as part of the routine",
        "footage": ["gummies", "gummy vitamins", "morning routine", "healthy breakfast"],
        "supplement": True,
    },
}

ROUTINE_IMAGES = {"am": IMG + "9cd34b3653.webp", "pm": IMG + "3cddfc1caa.webp"}
CATEGORY_IMAGES = {"skin": IMG + "19151b02b1.webp", "eyes": IMG + "a1ccf4272e.webp",
                   "hair": IMG + "6e7929c70b.webp", "wellness": IMG + "e7191177b9.webp"}

# Ideas a video can be built around. The robot rotates these.
ANGLES = {
    "spotlight": "product spotlight: show the texture, say what it is and the one moment it fits into "
                 "the day, in the brand's own words",
    "ingredient": "ingredient explainer like 'what GHK-Cu actually is', using ONLY the fact sheet, then "
                  "link it to the product that has it",
    "tip": "one quick, useful skincare or haircare habit from the fact sheet that people get wrong, "
           "then show the product that fits that step",
    "routine": "the 10-minute routine (morning or night) as fast steps, with the products in order",
    "myth": "a common myth about the ingredient or habit, then what is actually true (fact sheet only)",
    "pov": "a relatable POV / mini-moment for 18-35 year olds (early class, big night out, gym, exam week) "
           "where the product fits in naturally, no promises of results",
}

# Safe, well-established facts the writer may use. Nothing else counts as a fact.
FACT_SHEET = """\
- GHK-Cu is a copper peptide: a tiny chain of three amino acids (glycine, histidine, lysine) bound to copper. \
It was first identified in human blood plasma in 1973. GHK-Cu solutions are naturally blue because of the \
copper. In skincare it is used for firmer-looking, smoother-looking skin.
- Copper peptides and retinol are often used on different nights, especially for sensitive skin.
- PDRN stands for polydeoxyribonucleotide: DNA fragments, usually from salmon. It became popular through \
Korean skincare ("salmon DNA" skincare).
- Retinol is a form of vitamin A. It is used at night because sunlight breaks it down, and it can make \
skin more sensitive to the sun, so SPF every morning matters. Start slowly, a few nights a week.
- Caffeine is used in eye products to help under-eyes look less puffy for the day.
- Patch test any new product first.
- Serums: results take time. Skin serums 4-8 weeks, scalp serums 8-12 weeks of daily use. Results vary.
- Eye patches and the mist work the same day (fresh, hydrated look).
- Rosemary is a popular scalp-care ingredient in daily scalp rituals; massage helps you spread it evenly.
- Order of a simple routine: mist, serum, moisturiser, then SPF in the morning.
- AscendLab morning routine (4 min): mist, Bounce Ball Serum, eye patches 3 times a week, SPF daily.
- AscendLab night routine (5 min): mist, retinol OR GHK-Cu serum, moisturiser, scalp serum.
- AscendLab ships from Cape Town, courier anywhere in South Africa, in a plain, discreet box.
"""

# Never allowed on screen or in the voice. Checked with a simple word match after writing.
BANNED = [
    "cure", "cures", "treat", "treats", "treatment", "heal", "heals", "healing", "regrow", "regrows",
    "regrowth", "hair loss", "baldness", "alopecia", "acne", "eczema", "psoriasis", "rosacea", "disease",
    "medical", "medicine", "prescription", "doctor", "dermatologist recommended", "clinically proven",
    "proven", "guarantee", "guaranteed", "miracle", "permanent", "permanently", "erase", "erases",
    "eliminate", "eliminates", "reverse", "reverses", "anti-aging", "younger", "collagen production",
    "stimulates", "boosts collagen", "before and after", "before-and-after", "immune", "detox",
    "skin lightening", "lightening", "whitening", "minoxidil", "fda", "sahpra", "100%", "overnight",
]
