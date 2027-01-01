#!/usr/bin/env python3
"""Build Pinterest queues from live Etsy packs and the champion pools.

The posting queue contains only images that are actually included in a live
Etsy pack. Champion-pool images are written to a separate HOLD queue because
they are not contents of the linked live packs; posting them as product pins
would send buyers to a pack that does not contain the pictured design.

Listing URLs are never synthesized from listing IDs. They are read from the
Etsy API ``url`` field.

Liveness source of truth is the LIVE Etsy API active-listing list, fetched
at build time (``fetch_live_active_listings`` + ``reconcile_packs_with_live``).
The daily stats snapshots are NOT a liveness oracle: on 2026-12-25 a stale
07:49 snapshot showing only 13 active listings caused the S1 Surreal pack
(live since that morning) to be silently excluded from the pin queue, and
L37 was dropped from the pending list. Any mismatch between PACKS and the
live active set — in either direction — is now a hard build error, never a
silent exclusion. Snapshot extraction remains only as an explicit offline
fallback (``--source snapshot``).

Description preservation (2026-12-25): pin descriptions in the pending /
batch queues were rewritten BY HAND, per image, to the Banula three-part
formula (handwritten scene sentence + use sentence + full-pack CTA with the
real listing URL). A rebuild must NEVER regenerate over them:
``load_existing_descriptions`` indexes the descriptions already on disk in
``pin_queue_pending.json`` / ``pin_queue_batch1.json`` by (pack, image) and
``apply_preserved_descriptions`` restores them onto the rebuilt items.
Only genuinely new items (no on-disk counterpart) get a description from
``build_fresh_description`` — and that is a SKELETON, not a finished
description: its scene slot is an explicit TODO marker, and every such item
is listed under ``needs_handwritten_scene`` in the build result so a human
writes the scene sentence before the pin is posted. A template sentence
must never pose as a per-image description.
"""
import argparse
import glob
import json
import os
import re
import sys
from urllib.parse import urlparse

WORKSPACE = os.path.expanduser("~/workspace")
DEFAULT_STATS_DIR = os.path.join(
    WORKSPACE, "goals/etsy-zenpixelwalls-30/hidden_files/stats")
DEFAULT_ART_ROOT = os.path.join(WORKSPACE, "instagram-setup/wallpaper-art")
DEFAULT_PROMO_DIR = os.path.join(WORKSPACE, "pinterest-promo")

PACKS = {
    "L23": {
        "listing_id": 4646256549,
        "board": "Zen Minimal Wallpapers",
        "directory": "l23-zen-minimal",
        "file_prefix": "zen-minimal_L23_phone_1170x2532_",
        "pack_title": "Let Go | Zen Minimal Lockscreen Wallpapers",
        "designs": [
            "Let Go", "Be Still", "Breathe", "Less, But Better", "Soft Heart",
            "This Too Shall Pass", "Quiet Mind", "Slow Down", "Enough",
            "Begin Again",
        ],
        "description": (
            "A quiet lock-screen design from the Zen Minimal pack: one small "
            "motif, one short phrase and generous negative space. The 10-design "
            "digital pack includes matching lock-screen and clean home-screen "
            "versions in 4K. Instant download on Etsy. #zenwallpaper "
            "#minimalwallpaper #lockscreen #calmaesthetic"
        ),
    },
    "L24": {
        "listing_id": 4646633781,
        "board": "Zen Animal Wallpapers",
        "directory": "l24-zen-animals",
        "file_prefix": "zen-animals_L24_phone_1170x2532_",
        "pack_title": "Zen Animal Wallpapers | Cute Minimal Lockscreen Pack",
        "designs": [
            "Meditating Cat", "White Rabbit and Moon", "Sleeping Fox",
            "Red Panda on a Branch", "Lone Penguin", "Fawn in Morning Mist",
            "Hedgehog", "Floating Otter", "Owl in Warm Darkness", "Seal Pup",
        ],
        "description": (
            "A small animal, a quiet phrase and a lot of empty sky. This design "
            "is from the 10-piece Zen Animal digital wallpaper pack, with "
            "matching lock-screen and clean home-screen versions in 4K. "
            "Instant download on Etsy. #animalwallpaper #cutewallpaper "
            "#zenwallpaper #lockscreen"
        ),
    },
    "L25": {
        "listing_id": 4646611784,
        "board": "Zen Landscape Wallpapers",
        "directory": "l25-zen-landscapes",
        "file_prefix": "zen-landscapes_L25_phone_1170x2532_",
        "pack_title": "Zen Landscape Wallpapers | Mountain Lockscreen Pack",
        "designs": [
            "Snow Mountain Sunrise", "Sea-of-Clouds Ridges",
            "Coastal Cliff Sunset", "Desert Milky Way", "Misty Pine Forest",
            "Glacier Lake", "Canyon River", "Autumn Lake", "Aurora Snowfield",
            "Lone Peak Above Clouds",
        ],
        "description": (
            "A quiet, low-saturation landscape with clean space for the clock. "
            "This design is from the 10-piece Zen Landscape digital wallpaper "
            "pack, with matching lock-screen and clean home-screen versions "
            "in 4K. Instant download on Etsy. #landscapewallpaper "
            "#naturewallpaper #zenwallpaper #lockscreen"
        ),
    },
    "L27": {
        "listing_id": 4647436371,
        "board": "Zen Animal Wallpapers",
        "directory": "l27-zen-animals-champions",
        "file_prefix": "zen-animals_L27_phone-lockscreen_1170x2532_",
        "pack_title": "Zen Animal Wallpapers Vol. 2 | Minimal Lockscreen Pack",
        "designs": [
            "Seal Pup", "Twin Owlets", "Rabbit in Mist", "Sleeping Red Panda",
            "Hedgehog", "Red Panda in Bamboo", "Squirrel", "Deer in Meadow",
            "Fox on Ridge", "Crane in Mist",
        ],
        "description": (
            "A small animal, a quiet phrase and a lot of empty sky. This design "
            "is from the 10-piece Zen Animal Vol. 2 digital wallpaper pack, "
            "with matching lock-screen and clean home-screen versions in 4K. "
            "Instant download on Etsy. #animalwallpaper #cutewallpaper "
            "#zenwallpaper #lockscreen"
        ),
    },
    "L28": {
        "listing_id": 4647464162,
        "board": "Zen Landscape Wallpapers",
        "directory": "l28-zen-landscapes-champions",
        "file_prefix": "zen-landscapes_L28_phone-lockscreen_1170x2532_",
        "pack_title": "Zen Landscape Wallpapers Vol. 2 | Minimal Lockscreen Pack",
        "designs": [
            "Sea of Clouds", "Alpine Lake", "Volcano", "Lone Peak",
            "Misty Lake", "Glacier Fjord", "Rice Terraces", "Misty Coast",
            "Foggy Dunes", "Waterfall Valley",
        ],
        "description": (
            "A quiet, low-saturation landscape with clean space for the clock. "
            "This design is from the 10-piece Zen Landscape Vol. 2 digital "
            "wallpaper pack, with matching lock-screen and clean home-screen "
            "versions in 4K. Instant download on Etsy. #landscapewallpaper "
            "#naturewallpaper #zenwallpaper #lockscreen"
        ),
    },
    "L29": {
        "listing_id": 4647505300,
        "board": "Zen Animal Wallpapers",
        "directory": "l29-illustration-champions",
        "file_prefix": "illustration_L29_phone-lockscreen_1170x2532_",
        "pack_title": "Illustrated Animal Wallpapers | Hand-Drawn Lockscreen Pack",
        "designs": [
            "Orange Cat in Rain", "Twin Owls", "Red Fox in Autumn",
            "White Rabbit", "Curled Fox", "Black Cat and Moon",
            "Fawn Among Blossoms", "Deer by Birch Trees",
            "Hedgehog in Garden", "Bear Cub in Meadow",
        ],
        "description": (
            "A hand-drawn animal, a quiet phrase and soft watercolor space. "
            "This design is from the 10-piece Illustrated Animal digital "
            "wallpaper pack, with matching lock-screen and clean home-screen "
            "versions in 4K. Instant download on Etsy. #illustratedwallpaper "
            "#animalwallpaper #cutewallpaper #lockscreen"
        ),
    },
    "L30": {
        "listing_id": 4647517202,
        "board": "Zen Landscape Wallpapers",
        "directory": "l30-snow-champions",
        "file_prefix": "snow_L30_phone-lockscreen_1170x2532_",
        "pack_title": "Snow Wallpapers | Winter Lockscreen Pack",
        "designs": [
            "Snowy Lake and Pines", "Cabin Window in Snow",
            "Bare Tree and Moon", "Frozen River", "Field Fence in Snow",
            "Lake at Dawn", "Frozen Falls", "Forest Path in Snow",
            "Ridge Sunrise", "Mirror Lake",
        ],
        "description": (
            "A quiet winter scene with clean space for the clock. This design "
            "is from the 10-piece Snow digital wallpaper pack, with matching "
            "lock-screen and clean home-screen versions in 4K. Instant "
            "download on Etsy. #snowwallpaper #winterwallpaper "
            "#naturewallpaper #lockscreen"
        ),
    },
    "L31": {
        "listing_id": 4647540278,
        "board": "Zen Minimal Wallpapers",
        "directory": "l31-zen-champions",
        "file_prefix": "zen_L31_phone-lockscreen_1170x2532_",
        "pack_title": "Zen Wallpapers | Minimal Lockscreen Pack",
        "designs": [
            "Bamboo Shadow", "Candle and Stone", "Incense Smoke",
            "Kettle Shadow", "Moss Steps", "Stone Lantern", "Stone Stack",
            "Tea Steam", "Bronze Bell", "Stone Lantern at Dusk",
        ],
        "description": (
            "A quiet zen still life: one small motif, one short phrase and "
            "generous negative space. This design is from the 10-piece Zen "
            "digital wallpaper pack, with matching lock-screen and clean "
            "home-screen versions in 4K. Instant download on Etsy. "
            "#zenwallpaper #minimalwallpaper #lockscreen #calmaesthetic"
        ),
    },
    "L32": {
        "listing_id": 4647688041,
        "board": "Zen Landscape Wallpapers",
        "directory": "l32-sunset-champions",
        "file_prefix": "sunset_L32_phone-lockscreen_1170x2532_",
        "pack_title": "Sunset Wallpapers | Dusk Lockscreen Pack",
        "designs": [
            "Sea Horizon", "Lake Pier", "Marsh Reeds", "Dune Grass",
            "Marsh Boardwalk", "Lake Pier Glow", "Reed Bank at Dusk",
            "Dune Grass Sky", "Stone Jetty Sky", "Glow Shore",
        ],
        "description": (
            "A quiet dusk scene with a clean sky for the clock. This design "
            "is from the 10-piece Sunset digital wallpaper pack, with matching "
            "lock-screen and clean home-screen versions in 4K. Instant "
            "download on Etsy. #sunsetwallpaper #duskwallpaper "
            "#naturewallpaper #lockscreen"
        ),
    },
    "L33": {
        "listing_id": 4647752549,
        "board": "Zen Landscape Wallpapers",
        "directory": "l33-lavender-champions",
        "file_prefix": "lavender_L33_phone-lockscreen_1170x2532_",
        "pack_title": "Lavender Wallpapers | Purple Field Lockscreen Pack",
        "designs": [
            "Cottage Rows", "Lone Tree", "Rows at Dusk", "Field Path",
            "Stone Cottage Path", "Lake Glow", "Rows to the Sun",
            "Hillside Warm", "Hillside Curves", "Rows Perspective",
        ],
        "description": (
            "A quiet lavender field at evening light with a clean sky for "
            "the clock. This design is from the 10-piece Lavender digital "
            "wallpaper pack, with matching lock-screen and clean "
            "home-screen versions in 4K. Instant download on Etsy. "
            "#lavenderwallpaper #purplewallpaper #naturewallpaper "
            "#lockscreen"
        ),
    },
    "L34": {
        "listing_id": 4647775922,
        "board": "Zen Landscape Wallpapers",
        "directory": "l34-bamboo-champions",
        "file_prefix": "bamboo_L34_phone-lockscreen_1170x2532_",
        "pack_title": "Bamboo Wallpapers | Green Grove Lockscreen Pack",
        "designs": [
            "Stream Micro", "Stream Micro Alt", "Creek Rapids",
            "Creek Rapids Alt", "Lake Ripples", "Stream Moss",
            "Stream Wet", "Stream Wet Alt", "Stream Glow",
            "Clearing Sun",
        ],
        "description": (
            "A quiet bamboo grove with real water over stone and a clean "
            "sky for the clock. This design is from the 10-piece Bamboo "
            "digital wallpaper pack, with matching lock-screen and clean "
            "home-screen versions in 4K. Instant download on Etsy. "
            "#bamboowallpaper #greenwallpaper #naturewallpaper "
            "#lockscreen"
        ),
    },
    "L35": {
        "listing_id": 4647836309,
        "board": "Zen Landscape Wallpapers",
        "directory": "l35-ginkgo-champions",
        "file_prefix": "ginkgo_L35_phone-lockscreen_1170x2532_",
        "pack_title": "Ginkgo Wallpapers | Golden Leaves Lockscreen Pack",
        "designs": [
            "Avenue Sun", "Avenue Sunset", "Falling Leaves",
            "Leaf Carpet Sky", "Lantern Path", "Pond Glow", "Pond",
            "Stone Steps", "Carpet Tree", "Terrace Carpet",
        ],
        "description": (
            "Golden ginkgo leaves and a clean sky for the clock. This design "
            "is from the 10-piece Ginkgo digital wallpaper pack, with "
            "matching lock-screen and clean home-screen versions in 4K. "
            "Instant download on Etsy. #ginkgowallpaper #autumnwallpaper "
            "#naturewallpaper #lockscreen"
        ),
    },
    "L36": {
        "listing_id": 4647897739,
        "board": "Zen Landscape Wallpapers",
        "directory": "l36-maple-champions",
        "file_prefix": "maple_L36_phone-lockscreen_1170x2532_",
        "pack_title": "Maple Wallpapers | Crimson Leaves Lockscreen Pack",
        "designs": [
            "Temple Wall", "Mountain Mist", "Stream Bridge",
            "Pond Leaf Water", "Branch Over Stream", "Creek Falls",
            "Stream Glow", "Pond Sun", "Stream Bridge II",
            "Stream Bridge III",
        ],
        "description": (
            "Crimson maple leaves and a clean sky for the clock. This "
            "design is from the 10-piece Maple digital wallpaper pack, "
            "with matching lock-screen and clean home-screen versions "
            "in 4K. Instant download on Etsy. #maplewallpaper "
            "#autumnwallpaper #naturewallpaper #lockscreen"
        ),
    },
    "L37": {
        "listing_id": 4648089701,
        "board": "Zen Landscape Wallpapers",
        "directory": "l37-lotus-champions",
        "file_prefix": "lotus_L37_phone-lockscreen_1170x2532_",
        "pack_title": "Lotus Wallpapers | Pink Lotus Lockscreen Pack",
        "designs": [
            "Beholding At Ease", "All Things Mind Only",
            "Seeing Aggregates Empty", "Look At It Thus",
            "No Wisdom No Attainment", "Far From Delusions",
            "Original Face", "Beyond Words", "All Returns To One",
            "Seeing One's Nature",
        ],
        "description": (
            "A pink lotus bloom half-hidden behind broad leaves on a calm "
            "mist-toned pond, with clean water above for the clock. This "
            "design is from the 10-piece Lotus digital wallpaper pack, "
            "with matching lock-screen and clean home-screen versions "
            "in 4K. Instant download on Etsy. #lotuswallpaper "
            "#flowerwallpaper #naturewallpaper #lockscreen"
        ),
    },
    "L38": {
        "listing_id": 4648652644,
        "board": "Zen Landscape Wallpapers",
        "directory": "l38-mistforest-champions",
        "file_prefix": "mistforest_L38_phone-lockscreen_1170x2532_",
        "pack_title": "Mist Forest Wallpapers | Misty Forest Lockscreen Pack",
        "designs": [
            "All Things Are Impermanent", "Dwell Nowhere",
            "No Hindrance In The Mind", "Form Is Emptiness",
            "Not Born, Not Destroyed", "A Dream, A Bubble",
            "A Flower, A World", "Originally, Not A Single Thing",
            "The Ordinary Mind Is The Way", "Go Drink Tea",
        ],
        "description": (
            "A quiet misty forest over still water with clean space for "
            "the clock. This design is from the 10-piece Mist Forest "
            "digital wallpaper pack, with matching lock-screen and clean "
            "home-screen versions in 4K. Instant download on Etsy. "
            "#forestwallpaper #mistyforest #naturewallpaper #lockscreen"
        ),
    },
    "L39": {
        "listing_id": 4650721798,
        "board": "Zen Landscape Wallpapers",
        "directory": "l39-canyon-champions",
        "file_prefix": "canyon_L39_phone-lockscreen_1170x2532_",
        "pack_title": "Canyon Wallpapers | Natural Arch Lockscreen Pack",
        "designs": [
            "Beholding At Ease", "All Things Mind Only",
            "Seeing Aggregates Empty", "Look At It Thus",
            "No Wisdom No Attainment", "Far From Delusions",
            "Original Face", "Beyond Words", "All Returns To One",
            "Seeing One's Nature",
        ],
        "description": (
            "A sunlit natural stone arch spanning a desert river with "
            "clean sky for the clock. This design is from the 10-piece "
            "Canyon digital wallpaper pack, with matching lock-screen "
            "and clean home-screen versions in 4K. Instant download "
            "on Etsy. #canyonwallpaper #desertwallpaper "
            "#naturewallpaper #lockscreen"
        ),
    },
    "S1": {
        "listing_id": 4648074033,
        "board": "Zen Surreal Wallpapers",
        "directory": "s1-surreal-innovation",
        "file_prefix": "surreal_S1_phone_1170x2532_",
        "pack_title": "Surreal Wallpapers | Dreamlike Lockscreen Pack",
        "designs": [
            "Moon Lantern Boat", "Whale Above the Fields",
            "Deer Drinking the Moon", "Cat with a Koi Shadow",
            "Shadow Knocks First", "Moon Stamp", "Tide Delivery",
            "Vine Slow Mail", "Drying Sunlight", "Sea in the Bed",
        ],
        "description": (
            "One small impossibility, told warmly: clean surreal art "
            "with no text and quiet sky left open for the clock. This "
            "design is from the 10-piece Surreal Dreams digital "
            "wallpaper pack in 4K. Instant download on Etsy. "
            "#surrealwallpaper #dreamywallpaper #lockscreen "
            "#phonewallpaper"
        ),
    },
}

CHAMPION_TARGETS = {
    "zen": "L23",
    "text": "L23",
    "animals": "L24",
    "illustration-animals": "L24",
    "landscape": "L25",
}

REQUIRED_FIELDS = {
    "listing_key", "listing_id", "image_path", "title", "description",
    "link", "alt_text", "board",
}

# Display name used in the full-pack CTA of a fresh description skeleton
# ("Tap to explore the full <name> wallpaper pack on Etsy: <url>"). These
# match the names used in the 2026-12-25 handwritten rewrite; they do NOT
# derive mechanically from pack_title (e.g. L30 is "Winter Snow", not
# "Snow"), so they are pinned here explicitly.
CTA_PACK_NAMES = {
    "L23": "Zen Minimal",
    "L24": "Zen Animal",
    "L25": "Zen Landscape",
    "L27": "Zen Animal Vol. 2",
    "L28": "Zen Landscape Vol. 2",
    "L29": "Illustrated Animal",
    "L30": "Winter Snow",
    "L31": "Zen Minimal",
    "L32": "Sunset",
    "L33": "Lavender Fields",
    "L34": "Bamboo Grove",
    "L35": "Golden Ginkgo",
    "L36": "Crimson Maple",
    "L37": "Pink Lotus",
    "L38": "Mist Forest",
    "L39": "Canyon Light",
    "S1": "Surreal Dreams",
}

# Scene slot of a fresh description skeleton. The marker is deliberately
# unmissable: a skeleton description must never be mistaken for (or posted
# as) a finished per-image description.
SCENE_TODO_MARKER = (
    "[TODO-HANDWRITTEN-SCENE: write the scene sentence for THIS exact "
    "image (subject + light + mood) before this pin is posted]"
)

# Use-sentence slot of the Banula three-part formula, cycled by design
# index. Wording is taken from the 2026-12-25 handwritten rewrite.
USE_SENTENCE_VARIANTS = (
    "Perfect for a calm iPhone lock screen and a deep breath every time "
    "you unlock",
    "Perfect for a serene iPhone lock screen and home screen, and a "
    "softer start to the day",
    "Perfect for a peaceful iPhone lock screen, made for slowing down "
    "and finding focus",
)

# Hashtag tails (2026-12-26, Pinterest learning scan — head-pin SEO third
# form): a finished description is scene sentence + full-pack CTA, then a
# tail of 4-8 topic hashtags (e.g. "#sunset #ocean #wallpaper",
# "#phonewallpaper"). Tails are per-pack topic sets — never one global
# string for the whole queue — plus one design-specific tag derived from
# the design name. (L38's tail set was pinned here on 2026-12-26 before
# its PACKS entry existed, because its items already sat in the on-disk
# queues; the PACKS entry followed the same day.)
PACK_HASHTAGS = {
    "L23": ["#zenwallpaper", "#minimalwallpaper", "#phonewallpaper",
            "#lockscreen", "#calmaesthetic", "#minimalism"],
    "L24": ["#animalwallpaper", "#cutewallpaper", "#phonewallpaper",
            "#lockscreen", "#zenwallpaper", "#kawaiiwallpaper"],
    "L25": ["#landscapewallpaper", "#naturewallpaper", "#phonewallpaper",
            "#lockscreen", "#mountainwallpaper", "#zenwallpaper"],
    "L27": ["#animalwallpaper", "#phonewallpaper", "#lockscreen",
            "#cutewallpaper", "#zenanimals", "#minimalwallpaper"],
    "L28": ["#landscapewallpaper", "#naturewallpaper", "#phonewallpaper",
            "#lockscreen", "#scenicwallpaper", "#zenwallpaper"],
    "L29": ["#illustratedwallpaper", "#animalwallpaper", "#phonewallpaper",
            "#lockscreen", "#cutewallpaper", "#watercolorart"],
    "L30": ["#winterwallpaper", "#snowwallpaper", "#phonewallpaper",
            "#lockscreen", "#naturewallpaper", "#winteraesthetic"],
    "L31": ["#zenwallpaper", "#minimalwallpaper", "#phonewallpaper",
            "#lockscreen", "#calmaesthetic", "#zenspace"],
    "L32": ["#sunset", "#sunsetwallpaper", "#ocean", "#phonewallpaper",
            "#lockscreen", "#naturewallpaper"],
    "L33": ["#lavender", "#lavenderfields", "#purplewallpaper",
            "#phonewallpaper", "#lockscreen", "#naturewallpaper"],
    "L34": ["#bamboo", "#bambooforest", "#greenwallpaper",
            "#phonewallpaper", "#lockscreen", "#naturewallpaper"],
    "L35": ["#ginkgo", "#autumnwallpaper", "#fallwallpaper",
            "#phonewallpaper", "#lockscreen", "#naturewallpaper"],
    "L36": ["#maple", "#autumnwallpaper", "#fallleaves",
            "#phonewallpaper", "#lockscreen", "#naturewallpaper"],
    "L37": ["#lotus", "#lotusflower", "#flowerwallpaper",
            "#phonewallpaper", "#lockscreen", "#zenwallpaper"],
    "L38": ["#forest", "#mistyforest", "#foggyforest", "#phonewallpaper",
            "#lockscreen", "#naturewallpaper"],
    "L39": ["#canyon", "#canyonwallpaper", "#desertwallpaper",
            "#phonewallpaper", "#lockscreen", "#naturewallpaper"],
    "S1": ["#surrealwallpaper", "#dreamywallpaper", "#surrealart",
           "#phonewallpaper", "#lockscreen", "#fantasywallpaper"],
}

GENERIC_HASHTAGS = ["#phonewallpaper", "#lockscreen", "#wallpaper",
                    "#naturewallpaper"]

_DESIGN_STOPWORDS = {
    "a", "an", "the", "and", "of", "in", "on", "at", "with", "above",
    "under", "over", "to", "by", "from", "into", "onto", "ii", "iii",
    "vol",
}

# A design name whose FIRST content word is one of these is a phrase or
# sentence (sutra lines like "All Returns To One", "Go Drink Tea",
# "Seeing One's Nature"), not a noun phrase — sliding into the name
# produces junk tags (#allreturns, #godrink), so no design tag is
# derived at all and the pack set alone carries the tail.
_DESIGN_PHRASE_STARTERS = {
    "all", "go", "see", "seeing", "be", "is", "are", "no", "beyond",
    "far", "let", "this", "one", "look", "beholding",
}

_HASHTAG_RE = re.compile(r"#\w+")


def design_hashtag(design_name):
    """One design-specific hashtag from a design name, e.g.
    "Snowy Lake and Pines" -> "#snowylake", "Volcano" -> "#volcano",
    "Deer by Birch Trees" -> "#deerbirch". Returns None for
    phrase/sentence names (see _DESIGN_PHRASE_STARTERS) and for names
    with no usable content word."""
    words = [w.lower() for w in re.findall(r"[A-Za-z]+", design_name or "")
             if w.lower() not in _DESIGN_STOPWORDS]
    if not words or words[0] in _DESIGN_PHRASE_STARTERS:
        return None
    return "#" + "".join(words[:2])


def hashtag_tail(pack_key, design_name=None):
    """The 4-8 hashtag tail for one pin, as a leading-space string.

    Per-pack topic set plus the design-specific tag (inserted second,
    deduped). Packs without a pinned set fall back to the generic tail.
    """
    tags = list(PACK_HASHTAGS.get(pack_key, GENERIC_HASHTAGS))
    extra = design_hashtag(design_name)
    if extra and extra not in tags:
        tags.insert(1, extra)
    tags = tags[:8]
    if len(tags) < 4:  # defensive: the third form requires 4-8
        for tag in GENERIC_HASHTAGS:
            if tag not in tags:
                tags.append(tag)
            if len(tags) >= 4:
                break
    return " " + " ".join(tags)


def description_hashtag_count(description):
    """Hashtags in the trailing hashtag run of a description (0 when the
    description does not end with hashtags)."""
    tail = (description or "").rstrip()
    count = 0
    while tail:
        parts = tail.rsplit(" ", 1)
        last = parts[-1]
        if _HASHTAG_RE.fullmatch(last):
            count += 1
            tail = parts[0] if len(parts) == 2 else ""
        else:
            break
    return count


# Save call-to-action (four-part description template, formalized by the
# 2026-12-28 evening Pinterest learning session: scene sentence + Save
# call + full-pack CTA + hashtag tail). Two independent head-pin samples
# carry an explicit Save sentence: Sky Aesthetics' "Save to your aesthetic
# wallpaper board." (2026-12-26) and the koi AI pin's "Save this for daily
# calm and tranquility." (pin 1093741459794088177, 2026-12-28). The exact
# wording below is the one applied to the pending queue on 2026-12-30;
# batch1 copies and fresh skeletons missed it until 2027-01-01.
SAVE_CTA_SENTENCE = "Save this pin for later!"
_CTA_MARKER = "👉 Tap to explore the full"


def insert_save_cta(description):
    """Insert the Save call-to-action into a finished description.

    The Save sentence goes immediately before the full-pack CTA (the
    position it occupies in every pending-queue description). Idempotent:
    a description that already carries a Save sentence is returned
    unchanged. Raises ValueError when there is no full-pack CTA to anchor
    to, or when the result would exceed the 500-char pin limit, so a
    migration fails loudly instead of corrupting the queue.
    """
    description = (description or "").rstrip()
    if "Save" in description:
        return description
    marker = " " + _CTA_MARKER
    if marker not in description:
        raise ValueError(
            "Description has no full-pack CTA to anchor the Save "
            f"sentence: {description[:80]!r}")
    result = description.replace(
        marker, f" {SAVE_CTA_SENTENCE}" + marker, 1)
    if len(result) > 500:
        raise ValueError(
            f"Description would exceed 500 chars: {len(result)}")
    return result


def append_hashtag_tail(description, pack_key, design_name=None):
    """Append the hashtag tail to a finished description (idempotent).

    A description that already ends with >=4 hashtags is returned
    unchanged. Raises ValueError if the result would exceed the 500-char
    pin limit, so a migration fails loudly instead of breaking queue
    validation on the next rebuild.
    """
    description = (description or "").rstrip()
    if description_hashtag_count(description) >= 4:
        return description
    result = description + hashtag_tail(pack_key, design_name)
    if len(result) > 500:
        raise ValueError(
            f"Description would exceed 500 chars for {pack_key}: "
            f"{len(result)}")
    return result


# On-disk queue files whose descriptions are preserved across rebuilds.
PRESERVE_SOURCE_FILES = ("pin_queue_batch1.json", "pin_queue_pending.json")


def description_identity(item):
    """Stable (pack, image) identity used to match queue items across
    rebuilds. The image basename carries the pack file prefix + design
    index, so (source_pack, basename) survives title/URL regeneration."""
    return (item.get("source_pack"),
            os.path.basename(item.get("image_path", "")))


def load_existing_descriptions(promo_dir=DEFAULT_PROMO_DIR):
    """Index descriptions already on disk by (pack, image) identity.

    Reads the batch file first and the pending file second, so on any
    conflict the pending queue (the queue of record for posting) wins.
    Items with an empty description are skipped.
    """
    existing = {}
    for name in PRESERVE_SOURCE_FILES:
        path = os.path.join(promo_dir, name)
        if not os.path.isfile(path):
            continue
        with open(path, encoding="utf-8") as f:
            items = json.load(f)
        for item in items:
            description = (item.get("description") or "").strip()
            if description:
                existing[description_identity(item)] = description
    return existing


def build_fresh_description(pack_key, cfg, idx, url):
    """Three-part Banula SKELETON for a genuinely new queue item.

    Part 1 (scene sentence) is the TODO marker — it must be replaced by a
    handwritten per-image sentence before posting. Part 2 is the rotating
    use sentence; then the Save call-to-action (four-part template,
    2026-12-28); then the full-pack CTA carrying the item's real listing
    URL (never synthesized).
    """
    cta_name = CTA_PACK_NAMES.get(pack_key)
    if cta_name is None:
        cta_name = re.sub(r"\s+Wallpapers?$", "",
                          cfg["pack_title"].split("|")[0].strip())
    use_sentence = USE_SENTENCE_VARIANTS[(idx - 1) % len(USE_SENTENCE_VARIANTS)]
    designs = cfg.get("designs") or []
    design_name = designs[idx - 1] if 0 < idx <= len(designs) else None
    description = (
        f"{SCENE_TODO_MARKER} 🍃 {use_sentence} "
        f"{SAVE_CTA_SENTENCE} "
        f"👉 Tap to explore the full {cta_name} wallpaper pack on Etsy: {url}"
    )
    # Third form: hashtag tail AFTER the full-pack CTA.
    description += hashtag_tail(pack_key, design_name)
    return description[:500]


def apply_preserved_descriptions(items, existing):
    """Restore on-disk descriptions onto rebuilt items, in place.

    An item whose (pack, image) identity has an on-disk description keeps
    that description verbatim; anything else keeps the description it was
    built with. Returns how many items were preserved.
    """
    preserved = 0
    for item in items:
        description = existing.get(description_identity(item))
        if description and description != item.get("description"):
            item["description"] = description
            preserved += 1
    return preserved


def needs_handwritten_scene(items):
    """listing_keys whose description is still a fresh skeleton."""
    return [item["listing_key"] for item in items
            if SCENE_TODO_MARKER in (item.get("description") or "")]


def extract_listing_urls(stats_dir, listing_ids):
    """Return the latest Etsy API URL for each requested listing ID."""
    wanted = {int(x) for x in listing_ids}
    found = {}
    paths = sorted(glob.glob(os.path.join(stats_dir, "etsy_*.jsonl")))
    for path in paths:
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    record = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if record.get("type") != "snapshot":
                    continue
                for listing in record.get("listings", []):
                    lid = listing.get("listing_id")
                    if lid in wanted and listing.get("url"):
                        found[int(lid)] = listing["url"]
    missing = wanted - set(found)
    if missing:
        raise ValueError(f"No Etsy API URL found for listing IDs: {sorted(missing)}")
    for lid, url in found.items():
        validate_listing_url(lid, url)
    return found


def fetch_live_active_listings(client=None):
    """Return {listing_id: url} for every ACTIVE listing, from the live API.

    This is the only sanctioned liveness source for queue building. The
    Etsy client is imported lazily from ~/workspace/etsy-automation so unit
    tests can inject a fake client.
    """
    if client is None:
        etsy_dir = os.path.join(WORKSPACE, "etsy-automation")
        if etsy_dir not in sys.path:
            sys.path.insert(0, etsy_dir)
        from client import EtsyClient
        client = EtsyClient()
    shop_id = client.get_shop_id()
    found = {}
    offset = 0
    while True:
        page = client.get_shop_listings(
            shop_id, state="active", limit=100, offset=offset)
        results = page.get("results", [])
        for listing in results:
            lid = listing.get("listing_id")
            url = listing.get("url")
            if lid is None or not url:
                raise ValueError(
                    f"Live active listing missing id/url: {listing!r}")
            validate_listing_url(int(lid), url)
            found[int(lid)] = url
        if len(results) < 100:
            break
        offset += 100
    return found


def reconcile_packs_with_live(live_urls):
    """Hard-check PACKS against the live active set; return pack URL dict.

    Raises ValueError on ANY mismatch in either direction. A pack whose
    listing is not live must fail the build loudly (never be silently
    dropped, as S1 was on 2026-12-25), and a live listing with no PACKS
    entry means the queue config is stale and must be updated first.
    """
    pack_ids = {cfg["listing_id"] for cfg in PACKS.values()}
    live_ids = set(live_urls)
    not_live = pack_ids - live_ids
    if not_live:
        by_id = {cfg["listing_id"]: key for key, cfg in PACKS.items()}
        names = sorted(f"{by_id[i]} ({i})" for i in not_live)
        raise ValueError(
            "PACKS listings are not active on Etsy right now: "
            + ", ".join(names))
    uncovered = live_ids - pack_ids
    if uncovered:
        raise ValueError(
            "Live Etsy listings have no PACKS entry in build_pin_queue.py; "
            "add them before building: "
            + ", ".join(str(i) for i in sorted(uncovered)))
    return {lid: live_urls[lid] for lid in pack_ids}


def load_posted_pack_keys(promo_dir=DEFAULT_PROMO_DIR):
    """Pack keys already posted, per pinterest-promo/posted_pins.json."""
    path = os.path.join(promo_dir, "posted_pins.json")
    if not os.path.isfile(path):
        return set()
    with open(path, encoding="utf-8") as f:
        record = json.load(f)
    return set(record.get("packs_posted", {}))


def pending_items(posting, posted_pack_keys):
    """Posting-queue items whose pack has not been posted yet."""
    return [item for item in posting
            if item["source_pack"] not in posted_pack_keys]


def validate_listing_url(listing_id, url):
    parsed = urlparse(url)
    if parsed.scheme != "https" or parsed.netloc != "www.etsy.com":
        raise ValueError(f"Unexpected Etsy URL host for {listing_id}: {url}")
    if not parsed.path.startswith(f"/listing/{listing_id}/"):
        raise ValueError(f"Etsy URL does not match listing {listing_id}: {url}")
    return True


def _clean_title(text):
    # Titles are capped at 100 chars (Pinterest limit, enforced by
    # validate_queue). Truncate on a word boundary: a hard [:100] cut
    # left L38-08/L38-09 ending mid-word ("...Lockscreen P") on the
    # 2026-12-26 rebuild, the first pack whose titles overflow.
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= 100:
        return text
    cut = text[:100]
    if " " in cut:
        cut = cut.rsplit(" ", 1)[0]
    return cut.rstrip(" |")


def collect_pack_items(art_root, urls):
    # Every pin image carries the small 03 Z signature (2026-12-30 user
    # directive: all platforms except Etsy). Queue items point at the
    # signed copy under pinterest-promo/pin-signed/; the file is
    # generated here when the raw source exists (placeholder roots in
    # tests skip generation). See sign_pin_images.py.
    import sign_pin_images
    items = []
    for key, cfg in PACKS.items():
        root = os.path.join(art_root, cfg["directory"])
        for idx, design in enumerate(cfg["designs"], start=1):
            raw_path = os.path.join(root, f"{cfg['file_prefix']}{idx:02d}.jpg")
            sign_pin_images.ensure_pin_signed(raw_path)
            image_path = sign_pin_images.pin_signed_path(raw_path)
            # Core search term is "iPhone Wallpaper" (not "Phone Wallpaper"):
            # 2026-12-25 Pinterest learning scan found `iphone wallpaper` is
            # the cleanest-intent head term and head pins carry it verbatim,
            # while none of our queued titles contained "iPhone" at all.
            title = _clean_title(f"{design} iPhone Wallpaper | {cfg['pack_title']}")
            items.append({
                "listing_key": f"{key}-{idx:02d}",
                "listing_id": cfg["listing_id"],
                "image_path": image_path,
                "title": title,
                # Skeleton only — build_queues restores the on-disk
                # handwritten description for every item that already
                # exists in the pending/batch queues.
                "description": build_fresh_description(
                    key, cfg, idx, urls[cfg["listing_id"]]),
                "link": urls[cfg["listing_id"]],
                "alt_text": f"{design} design from {cfg['pack_title']}"[:500],
                "board": cfg["board"],
                "asset_status": "in_listing",
                "source_pack": key,
            })
    return items


def humanize_image_name(path):
    name = os.path.splitext(os.path.basename(path))[0]
    name = re.sub(r"^(champions|prov)_(r\d+|L26)(_lockscreen_2340x5064)?_", "", name)
    name = re.sub(r"^\d+[-_]", "", name)
    words = [w for w in re.split(r"[-_]+", name) if w]
    return " ".join(w.capitalize() for w in words) or "Zen Wallpaper"


def collect_champion_items(art_root, urls):
    items = []
    pool_root = os.path.join(art_root, "champion-pools")
    for category, pack_key in CHAMPION_TARGETS.items():
        cfg = PACKS[pack_key]
        category_dir = os.path.join(pool_root, category)
        for image_path in sorted(glob.glob(os.path.join(category_dir, "*.jpg"))):
            design = humanize_image_name(image_path)
            key_source = f"{category}-{os.path.splitext(os.path.basename(image_path))[0]}"
            listing_key = "CHAMP-" + re.sub(r"[^A-Za-z0-9]+", "-", key_source).strip("-")
            items.append({
                "listing_key": listing_key,
                "listing_id": cfg["listing_id"],
                "image_path": image_path,
                "title": _clean_title(
                    f"{design} iPhone Wallpaper | ZenPixelWalls Champion Pool"),
                "description": (
                    "Champion-pool preview from ZenPixelWalls. This image is "
                    "not yet a contents item in the linked live Etsy pack, so "
                    "this queue is staged on HOLD and must not be posted until "
                    "the image is added to a live listing. #zenwallpaper "
                    "#phonewallpaper"
                )[:500],
                "link": urls[cfg["listing_id"]],
                "alt_text": f"{design} champion-pool phone wallpaper preview"[:500],
                "board": cfg["board"],
                "asset_status": "champion_pool_unlisted",
                "source_pack": pack_key,
                "hold_reason": (
                    "Image is not currently included in the linked live Etsy "
                    "pack; add it to a live listing before posting."
                ),
            })
    return items


def validate_queue(items, *, require_files=True):
    seen = set()
    for item in items:
        missing = REQUIRED_FIELDS - set(item)
        if missing:
            raise ValueError(f"Queue item missing fields {sorted(missing)}: {item}")
        key = item["listing_key"]
        if key in seen:
            raise ValueError(f"Duplicate listing_key: {key}")
        seen.add(key)
        if len(item["title"]) > 100:
            raise ValueError(f"Title too long: {key}")
        if len(item["description"]) > 500:
            raise ValueError(f"Description too long: {key}")
        if len(item["alt_text"]) > 500:
            raise ValueError(f"Alt text too long: {key}")
        validate_listing_url(item["listing_id"], item["link"])
        if require_files and not os.path.isfile(item["image_path"]):
            raise FileNotFoundError(f"Queue image does not exist: {item['image_path']}")
        if require_files and not item["image_path"].lower().endswith((".jpg", ".jpeg", ".png")):
            raise ValueError(f"Unsupported queue image type: {item['image_path']}")
    return True


def _write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)


def build_queues(stats_dir=DEFAULT_STATS_DIR, art_root=DEFAULT_ART_ROOT,
                 promo_dir=DEFAULT_PROMO_DIR, source="live", live_urls=None):
    if source == "live":
        if live_urls is None:
            live_urls = fetch_live_active_listings()
        urls = reconcile_packs_with_live(live_urls)
    elif source == "snapshot":
        urls = extract_listing_urls(
            stats_dir, [cfg["listing_id"] for cfg in PACKS.values()])
    else:
        raise ValueError(f"Unknown queue source: {source}")
    posting = collect_pack_items(art_root, urls)
    champions = collect_champion_items(art_root, urls)
    # Preserve handwritten descriptions already on disk (see module
    # docstring): only items with no on-disk counterpart keep the fresh
    # skeleton, and those are reported in needs_handwritten_scene.
    existing = load_existing_descriptions(promo_dir)
    preserved = apply_preserved_descriptions(posting, existing)
    preserved += apply_preserved_descriptions(champions, existing)
    validate_queue(posting)
    validate_queue(champions)
    pending = pending_items(posting, load_posted_pack_keys(promo_dir))
    validate_queue(pending)
    posting_path = os.path.join(promo_dir, "pin_queue_batch1.json")
    champions_path = os.path.join(promo_dir, "pin_queue_champions_hold.json")
    pending_path = os.path.join(promo_dir, "pin_queue_pending.json")
    _write_json(posting_path, posting)
    _write_json(champions_path, champions)
    _write_json(pending_path, pending)
    return {
        "source": source,
        "posting_queue": posting_path,
        "posting_count": len(posting),
        "champions_queue": champions_path,
        "champions_count": len(champions),
        "pending_queue": pending_path,
        "pending_count": len(pending),
        "preserved_descriptions": preserved,
        "needs_handwritten_scene": needs_handwritten_scene(pending),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stats-dir", default=DEFAULT_STATS_DIR)
    parser.add_argument("--art-root", default=DEFAULT_ART_ROOT)
    parser.add_argument("--promo-dir", default=DEFAULT_PROMO_DIR)
    parser.add_argument(
        "--source", choices=("live", "snapshot"), default="live",
        help="live = reconcile PACKS against the live Etsy API active "
             "list (default); snapshot = offline fallback from stats "
             "snapshots (NOT a liveness oracle)")
    args = parser.parse_args()
    result = build_queues(args.stats_dir, args.art_root, args.promo_dir,
                          source=args.source)
    print(json.dumps(result, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
