#!/usr/bin/env python3
"""Re-render factory queue + l24/l25 videos in dynamic format.
Audio is lifted from each static version (same track/credit)."""
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from make_dynamic_reel import render

ROOT = Path.home() / "workspace/instagram-setup/wallpaper-art"

FACTORY = {
    "A1-cat-window-light": "warm enough to stay.",
    "L1-sea-of-clouds": "above the weather.",
    "T1-text-manmanlai": "",
    "Z2-zen-enso": "one breath, one circle.",
    "A2-rabbit-mist": "soft start.",
    "L2-alpine-lake": "still water, clear mind.",
    "T2-text-xinan-v2": "",
    "Z3-zen-bamboo-shadow": "bend, do not break.",
    "A3-duckling-pond": "small wake, big morning.",
}
L24_PHRASES = ["be still.", "breathe.", "soft heart.", "slow down.",
               "enough.", "begin again.", "be here.", "let it be.",
               "quiet mind.", "this too shall pass."]
L25_PHRASES = ["begin again.", "above the weather.", "let it settle.",
               "be still.", "this too shall pass.", "quiet mind.",
               "slow down.", "breathe.", "enough.", "be still."]


def jobs():
    fac = ROOT / "factory/2026-12-23"
    out = fac / "videos/dynamic"
    out.mkdir(parents=True, exist_ok=True)
    for name, phrase in FACTORY.items():
        yield (str(fac / name / "final.jpg"), phrase,
               str(fac / "videos" / f"{name}.mp4"), str(out / f"{name}.mp4"))
    for i, phrase in enumerate(L24_PHRASES, 1):
        d = ROOT / "l24-zen-animals"
        out = d / "videos/dynamic"
        out.mkdir(parents=True, exist_ok=True)
        yield (str(d / f"zen-animals_L24_homescreen_2340x5064_{i:02d}.jpg"),
               phrase, str(d / "videos/music" / f"zen-animals_L24_{i:02d}.mp4"),
               str(out / f"zen-animals_L24_{i:02d}.mp4"))
    for i, phrase in enumerate(L25_PHRASES, 1):
        d = ROOT / "l25-zen-landscapes"
        out = d / "videos/dynamic"
        out.mkdir(parents=True, exist_ok=True)
        yield (str(d / f"zen-landscapes_L25_homescreen_2340x5064_{i:02d}.jpg"),
               phrase,
               str(d / "videos/music" / f"zen-landscapes_L25_phone_1170x2532_{i:02d}.mp4"),
               str(out / f"zen-landscapes_L25_phone_1170x2532_{i:02d}.mp4"))


def one(job):
    img, phrase, audio, out = job
    if os.path.exists(out) and os.path.getsize(out) > 100_000:
        return f"skip {out}"
    render(img, phrase, audio, out)
    return f"done {out}"


if __name__ == "__main__":
    js = list(jobs())
    missing = [j for j in js if not os.path.exists(j[0]) or not os.path.exists(j[2])]
    for m in missing:
        print("MISSING", m)
    js = [j for j in js if j not in missing]
    print(f"{len(js)} jobs")
    with ProcessPoolExecutor(max_workers=3) as ex:
        for r in ex.map(one, js):
            print(r, flush=True)
