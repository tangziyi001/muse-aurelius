#!/usr/bin/env python3
"""Signed variants of Pinterest pin images (2026-12-30 user directive:
every post on every platform except Etsy carries the small 03 Z
signature; spec frozen in signature-test/add_signature.py).

Pin queue items point at raw 1170x2532 phone images in the pack dirs.
This module maps each raw path to a signed copy under
~/workspace/pinterest-promo/pin-signed/<basename> (native size, no
rescale) and generates it on demand. build_pin_queue.py routes new
queue items through here; running this file directly rewrites the
on-disk queue JSONs (pending + batch1) to the signed paths.
"""
import importlib.util
import json
import os

WORKSPACE = os.path.expanduser("~/workspace")
PROMO_DIR = os.path.join(WORKSPACE, "pinterest-promo")
SIGNED_DIR = os.path.join(PROMO_DIR, "pin-signed")
SIG_TOOL_PATH = os.path.join(
    WORKSPACE, "goals/etsy-zenpixelwalls-30/hidden_files/"
    "signature-test/add_signature.py")
LOGO_PATH = os.path.join(
    WORKSPACE, "instagram-setup/logo-redesign/logo-03-z-pixel-1080.png")


def _load_sig_tool():
    spec = importlib.util.spec_from_file_location("add_signature",
                                                  SIG_TOOL_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def pin_signed_path(raw_path):
    """Pure mapping: raw queue image path -> signed copy path."""
    return os.path.join(SIGNED_DIR, os.path.basename(raw_path))


def ensure_pin_signed(raw_path):
    """Generate the signed copy of raw_path if missing or stale.

    Returns the signed path, or None when the raw file does not exist
    (queue builders run against placeholder roots in tests).
    """
    if not os.path.isfile(raw_path):
        return None
    dst = pin_signed_path(raw_path)
    os.makedirs(SIGNED_DIR, exist_ok=True)
    if (os.path.exists(dst)
            and os.path.getmtime(dst) >= os.path.getmtime(raw_path)):
        return dst
    from PIL import Image
    tool = _load_sig_tool()
    out = tool.add_signature(Image.open(raw_path), Image.open(LOGO_PATH))
    tmp = dst + ".tmp.jpg"
    out.save(tmp, quality=92)
    os.replace(tmp, dst)
    return dst


def rewrite_queue_file(path):
    """Point every item in a queue JSON at its signed image copy."""
    with open(path, encoding="utf-8") as f:
        items = json.load(f)
    changed = 0
    for item in items:
        raw = item.get("image_path", "")
        if os.path.dirname(raw) == SIGNED_DIR:
            continue
        signed = ensure_pin_signed(raw)
        if signed:
            item["image_path"] = signed
            changed += 1
    if changed:
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(items, f, indent=1, ensure_ascii=False)
            f.write("\n")
        os.replace(tmp, path)
    return changed


def main():
    total = 0
    for name in ("pin_queue_pending.json", "pin_queue_batch1.json"):
        n = rewrite_queue_file(os.path.join(PROMO_DIR, name))
        print(f"{name}: {n} item(s) pointed at signed images")
        total += n
    print(f"total changed: {total}")


if __name__ == "__main__":
    main()
