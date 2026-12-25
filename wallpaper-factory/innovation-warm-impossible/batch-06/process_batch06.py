"""Batch-06 pool processing: upscale winners to 2340x5064, bright variant, boards."""
import os
from PIL import Image, ImageDraw, ImageFont

RAW = os.path.expanduser("~/workspace/wallpaper-factory/innovation-warm-impossible/batch-06/raw")
POOL = os.path.expanduser("~/workspace/wallpaper-factory/innovation-warm-impossible/pool")
BOARD_DIR = os.path.expanduser("~/workspace/instagram-setup/wallpaper-art/factory/2026-12-26-innovation-batch06")
REFS = os.path.expanduser("~/workspace/wallpaper-factory/innovation-warm-impossible/refs-etaophiuchi")
TARGET = (2340, 5064)

WINNERS = [
    ("d3-bird-station-A.webp", "innovation-21-bird-station", 9.2),
    ("d5-puddle-summer-A.webp", "innovation-22-puddle-summer", 9.3),
    ("d8-cloud-bus-D.webp", "innovation-23-cloud-bus", 9.2),
    ("d9-lightning-photo-R2A.webp", "innovation-24-lightning-photo", 9.2),
    ("d10-squirrel-bank-C.webp", "innovation-25-squirrel-bank", 9.2),
    ("d11-kite-fishing-B.webp", "innovation-26-kite-fishing", 9.2),
]
LEW = [
    ("ref1-moon-reel-DfF3fStxoco.jpg", "Lew ref1 moon reel 7.5"),
    ("ref2-fullmoon-DgdtvoFqrRH.jpg", "Lew ref2 fullmoon 6.5"),
    ("ref3-kraken-DgTGtdnkZ1c.jpg", "Lew ref3 kraken 9.0 GATE"),
    ("ref4-august-DgvfaABEZC-.jpg", "Lew ref4 august 8.8"),
]
CONCEPTS = {
    "bird-station": ["d3-bird-station-%s.webp" % c for c in "ABCDE"],
    "puddle-summer": ["d5-puddle-summer-%s.webp" % c for c in "ABCDE"],
    "cloud-bus": ["d8-cloud-bus-%s.webp" % c for c in "ABCDE"],
    "lightning-photo": ["d9-lightning-photo-%s.webp" % c for c in "ABCDE"] + ["d9-lightning-photo-R2%s.webp" % c for c in "ABCDE"],
    "squirrel-bank": ["d10-squirrel-bank-%s.webp" % c for c in "ABCDE"],
    "kite-fishing": ["d11-kite-fishing-%s.webp" % c for c in "ABCDE"],
}


def mean_brightness(im):
    g = im.convert("L").resize((64, 128))
    px = list(g.getdata())
    return sum(px) / len(px)


def brighten(im, factor=1.25):
    return im.point(lambda v: min(255, int(v * factor)))


def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def thumb(path, w, h):
    im = Image.open(path).convert("RGB")
    im.thumbnail((w, h * 4))
    canvas = Image.new("RGB", (w, h), (24, 24, 24))
    x = (w - im.width) // 2
    y = (h - im.height) // 2
    canvas.paste(im, (x, max(0, y)))
    return canvas


def board(rows, out, cell_w=360, cell_h=640, label_h=44):
    cols = max(len(r) for r in rows)
    W = cols * cell_w
    H = len(rows) * (cell_h + label_h)
    img = Image.new("RGB", (W, H), (16, 16, 16))
    d = ImageDraw.Draw(img)
    f = font(26)
    for ri, row in enumerate(rows):
        for ci, (path, label) in enumerate(row):
            x, y = ci * cell_w, ri * (cell_h + label_h)
            img.paste(thumb(path, cell_w, cell_h), (x, y))
            d.text((x + 8, y + cell_h + 8), label, fill=(255, 255, 255), font=f)
    img.save(out, quality=90)
    return out


def main():
    os.makedirs(POOL, exist_ok=True)
    os.makedirs(BOARD_DIR, exist_ok=True)
    results = {}
    for raw_name, slug, score in WINNERS:
        im = Image.open(os.path.join(RAW, raw_name)).convert("RGB")
        big = im.resize(TARGET, Image.LANCZOS)
        std_path = os.path.join(POOL, slug + ".png")
        big.save(std_path)
        br = brighten(big)
        br_path = os.path.join(POOL, slug + "-bright.png")
        br.save(br_path)
        results[slug] = {"score": score, "mean": round(mean_brightness(big), 1),
                         "mean_bright": round(mean_brightness(br), 1), "size": big.size}
        print(slug, results[slug])
    # winners vs Lew board
    top = [(os.path.join(REFS, f), lbl) for f, lbl in LEW]
    bot = [(os.path.join(POOL, slug + ".png"), "%s  %.1f" % (slug, sc)) for _, slug, sc in WINNERS[:4]]
    bot2 = [(os.path.join(POOL, slug + ".png"), "%s  %.1f" % (slug, sc)) for _, slug, sc in WINNERS[4:]]
    board([top, bot, bot2], os.path.join(BOARD_DIR, "board-winners-vs-lew.jpg"), cell_w=420, cell_h=760)
    # per-concept candidate boards
    win_raw = {w[0] for w in WINNERS}
    for concept, files in CONCEPTS.items():
        row = []
        for fn in files:
            lbl = fn.replace(".webp", "") + ("  WINNER" if fn in win_raw else "")
            row.append((os.path.join(RAW, fn), lbl))
        half = (len(row) + 1) // 2
        board([row[:half], row[half:]], os.path.join(BOARD_DIR, "board-%s.jpg" % concept), cell_w=400, cell_h=720)
    print("boards done")
    return results


if __name__ == "__main__":
    main()
