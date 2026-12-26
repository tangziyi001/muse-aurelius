#!/usr/bin/env python3
"""Prepare per-pack image folders for Baidu Netdisk folder-share migration.

Extracts each ZenPixelWalls-L<NN>-lockscreen.zip into a staging folder named
exactly as the registry pack name (e.g. "L37 荷花"), then verifies every
pack: exactly 10 JPG files, all 1170x2532, no collages/mockups (delivery
lockscreen originals only, identical content to the current zips).

Output: staging tree under netdisk-folders/ + manifest.json with per-pack
verification results. Uploading itself is done by a browser task (the
established 2026-12-24 route); this script only prepares and verifies.
"""
import json
import sys
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent
STAGING = BASE.parent / "netdisk-folders"
EXPECTED_SIZE = (1170, 2532)
EXPECTED_COUNT = 10

# Pack code -> folder name, exactly as in the netdisk-links.md registry.
PACKS = {
    "L23": "L23 禅意极简",
    "L24": "L24 禅意小动物",
    "L25": "L25 震撼风景",
    "L27": "L27 禅意小动物 Vol.2",
    "L28": "L28 禅意风景 Vol.2",
    "L29": "L29 手绘小动物",
    "L30": "L30 冬日雪景",
    "L31": "L31 禅意 Vol.2",
    "L32": "L32 晚霞",
    "L33": "L33 薰衣草",
    "L34": "L34 竹林",
    "L35": "L35 银杏",
    "L36": "L36 枫叶",
    "L37": "L37 荷花",
    "S1": "S1 创新 Surreal",
}


def verify_folder(folder: Path) -> dict:
    """Verify one staged pack folder. Returns a result dict."""
    files = sorted(p for p in folder.iterdir() if p.is_file())
    jpgs = [p for p in files if p.suffix.lower() in (".jpg", ".jpeg")]
    problems = []
    if len(files) != EXPECTED_COUNT:
        problems.append(f"file count {len(files)} != {EXPECTED_COUNT}")
    if len(jpgs) != len(files):
        problems.append(f"non-jpg files present: {[p.name for p in files if p not in jpgs]}")
    sizes = {}
    for p in jpgs:
        try:
            with Image.open(p) as im:
                sizes[p.name] = im.size
        except Exception as e:  # unreadable image
            problems.append(f"{p.name}: unreadable ({e})")
    bad = {n: s for n, s in sizes.items() if s != EXPECTED_SIZE}
    if bad:
        problems.append(f"wrong-size images: {bad}")
    return {
        "folder": folder.name,
        "count": len(jpgs),
        "all_1170x2532": len(sizes) == len(jpgs) and not bad,
        "ok": not problems,
        "problems": problems,
        "files": [p.name for p in jpgs],
    }


def prepare_pack(code: str, folder_name: str) -> dict:
    zip_path = BASE / f"ZenPixelWalls-{code}-lockscreen.zip"
    dest = STAGING / folder_name
    dest.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path) as zf:
        for info in zf.infolist():
            if info.is_dir():
                continue
            # zips are flat; keep basename only for safety
            target = dest / Path(info.filename).name
            target.write_bytes(zf.read(info.filename))
    result = verify_folder(dest)
    result["pack"] = code
    result["source_zip"] = zip_path.name
    return result


def main() -> int:
    results = []
    for code, folder_name in PACKS.items():
        r = prepare_pack(code, folder_name)
        results.append(r)
        status = "OK " if r["ok"] else "FAIL"
        print(f"{status} {code} {folder_name}: {r['count']} jpgs, "
              f"all1170x2532={r['all_1170x2532']} {r['problems']}")
    manifest = STAGING / "manifest.json"
    manifest.write_text(json.dumps(results, ensure_ascii=False, indent=2),
                        encoding="utf-8")
    print(f"\nmanifest: {manifest}")
    return 0 if all(r["ok"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
