#!/usr/bin/env python3
"""Etsy listing images: full vertical design on 4:5 canvas, never square-cropped collage.

Canvas 2000x2500. Background = blurred, darkened extension of the same design.
Foreground = the complete wallpaper, uncropped, centered with soft shadow.
Square center-crop (Etsy thumbnail) keeps the full design width and the
subject/text band (designs sit subject-low, text mid) inside the safe zone.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

W, H = 2000, 2500
BASE = Path.home() / "workspace/instagram-setup/wallpaper-art"
SERIF = str(BASE / "l23-zen-minimal/CormorantGaramond-Medium.ttf")
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PACKS = {
    "l23-zen-minimal": dict(listing=4646256549, cover=4, mockup=1,
                            others=[2, 3, 5, 7, 8, 9, 10],
                            title="Zen Minimal", sub="ten quiet reminders"),
    "l24-zen-animals": dict(listing=4646633781, cover=6, mockup=2,
                            others=[1, 3, 4, 5, 8, 9, 10],
                            title="Zen Animals", sub="ten small companions"),
    "l25-zen-landscapes": dict(listing=4646611784, cover=1, mockup=10,
                               others=[2, 3, 4, 6, 7, 8, 9],
                               title="Zen Landscapes", sub="ten vast silences"),
    "l27-zen-animals-champions": dict(
        listing=4647436371, cover=8, mockup=1,
        others=[2, 3, 4, 5, 6, 9, 10],
        title="Zen Animals Vol. 2", sub="ten more small companions"),
    "l28-zen-landscapes-champions": dict(
        listing=4647464162, cover=10, mockup=1,
        others=[2, 3, 4, 5, 6, 7, 8],
        title="Zen Landscapes Vol. 2", sub="ten more vast silences"),
    "l29-illustration-champions": dict(
        listing=4647505300, cover=8, mockup=1,
        others=[2, 3, 4, 6, 7, 9, 10],
        title="Illustrated Animals", sub="ten hand-drawn companions"),
    "l30-snow-champions": dict(
        listing=4647517202, cover=5, mockup=10,
        others=[1, 2, 4, 6, 7, 8, 9],
        title="Winter Snow", sub="ten quiet snowscapes"),
    "l32-sunset-champions": dict(
        listing=4647688041, cover=2, mockup=10,
        others=[1, 3, 4, 6, 7, 8, 9],
        title="Dusk & Sunset", sub="ten evenings, held still"),
    "l33-lavender-champions": dict(
        listing=4647752549, cover=5, mockup=6,
        others=[1, 2, 3, 4, 7, 8, 9],
        title="Lavender Fields", sub="ten purple evenings"),
    "l34-bamboo-champions": dict(
        listing=4647775922, cover=5, mockup=1,
        others=[2, 3, 4, 6, 7, 8, 9],
        title="Bamboo Grove", sub="ten green silences"),
    "l31-zen-champions": dict(
        listing=4647540278, cover=7, mockup=1,
        others=[2, 3, 4, 5, 6, 9, 10],
        title="Zen Minimal Vol. 2", sub="ten more quiet reminders"),
    "l35-ginkgo-champions": dict(
        listing=4647836309, cover=5, mockup=1,
        others=[2, 3, 4, 6, 7, 8, 9],
        title="Golden Ginkgo", sub="ten golden silences"),
    "l36-maple-champions": dict(
        listing=4647897739, cover=1, mockup=5,
        others=[2, 3, 4, 6, 7, 8, 9],
        title="Crimson Maple", sub="ten crimson silences"),
    "l37-lotus-champions": dict(
        listing=4648089701, cover=6, mockup=3,
        others=[2, 4, 5, 1, 7, 8, 9],
        title="Lotus Pond", sub="ten quiet blooms"),
    "l38-mistforest-champions": dict(
        listing=4648652644, cover=1, mockup=3,
        others=[2, 4, 5, 6, 7, 8, 9],
        title="Mist Forest", sub="ten quiet forests"),
    "l39-canyon-champions": dict(
        listing=4650721798, cover=1, mockup=5,
        others=[2, 6, 3, 4, 8, 9, 7],
        title="Canyon Light", sub="ten quiet canyons"),
    "s1-surreal-innovation": dict(
        listing=4648074033, cover=2, mockup=3,
        others=[1, 4, 5, 7, 8, 9, 10],
        title="Surreal Dreams", sub="ten warm impossibilities",
        format_line="clean designs, no text"),
}


def design_path(pack, n):
    # Older packs ship one phone file per design; newer packs split it into
    # lockscreen (with phrase) / homescreen (clean) — the listing template
    # shows the phrase version, so prefer lockscreen there.
    for pat in (f"*_phone_1170x2532_{n:02d}.jpg",
                f"*_phone-lockscreen_1170x2532_{n:02d}.jpg"):
        hits = sorted((BASE / pack).glob(pat))
        if hits:
            return hits[0]
    raise AssertionError(f"{pack} design {n} missing")


def background(img):
    scale = max(W / img.width, H / img.height)
    bg = img.resize((int(img.width * scale) + 1, int(img.height * scale) + 1),
                    Image.LANCZOS)
    x, y = (bg.width - W) // 2, (bg.height - H) // 2
    bg = bg.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(60))
    return ImageEnhance.Brightness(bg).enhance(0.72)


def rounded(img, radius):
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, img.width, img.height],
                                           radius, fill=255)
    out = Image.new("RGBA", img.size)
    out.paste(img, (0, 0))
    out.putalpha(mask)
    return out


def paste_shadow(canvas, fg, x, y):
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        [x, y + 24, x + fg.width, y + fg.height + 24], 48, fill=(0, 0, 0, 110))
    canvas.paste(Image.alpha_composite(canvas.convert("RGBA"),
                                       shadow.filter(ImageFilter.GaussianBlur(30))),
                 (0, 0))
    canvas.paste(fg, (x, y), fg)


def full_design(pack, n):
    img = Image.open(design_path(pack, n)).convert("RGB")
    canvas = background(img)
    fh = 2340
    fw = int(img.width * fh / img.height)
    fg = rounded(img.resize((fw, fh), Image.LANCZOS), 36)
    paste_shadow(canvas, fg, (W - fw) // 2, (H - fh) // 2)
    return canvas


def lockscreen(pack, n):
    img = Image.open(design_path(pack, n)).convert("RGB")
    canvas = background(img)
    ph, pw = 2260, int(2260 * 1170 / 2532) + 28
    x, y = (W - pw) // 2, (H - ph) // 2
    frame = Image.new("RGBA", (pw, ph), (18, 18, 20, 255))
    frame = rounded(frame.convert("RGB"), 110)
    paste_shadow(canvas, frame, x, y)
    screen = img.resize((pw - 28, ph - 28), Image.LANCZOS)
    canvas.paste(rounded(screen, 96), (x + 14, y + 14), rounded(screen, 96))
    d = ImageDraw.Draw(canvas)
    cx = W // 2
    # dynamic island
    d.rounded_rectangle([cx - 110, y + 44, cx + 110, y + 96], 26, fill=(0, 0, 0))
    # date + clock, white with soft shadow
    for text, font, ty in [("Wednesday, December 23",
                            ImageFont.truetype(SANS, 52), y + 210),
                           ("9:41", ImageFont.truetype(SANS_B, 230), y + 285)]:
        d.text((cx + 2, ty + 2), text, font=font, fill=(0, 0, 0),
               anchor="ma")
        d.text((cx, ty), text, font=font, fill=(255, 255, 255), anchor="ma")
    # flashlight / camera + home bar
    for bx in (x + 130, x + pw - 130):
        d.ellipse([bx - 52, y + ph - 215, bx + 52, y + ph - 111],
                  fill=(40, 40, 44))
    d.rounded_rectangle([cx - 170, y + ph - 62, cx + 170, y + ph - 48], 7,
                        fill=(255, 255, 255))
    return canvas


def info_image(pack, cfg):
    img = Image.open(design_path(pack, cfg["cover"])).convert("RGB")
    canvas = background(img)
    d = ImageDraw.Draw(canvas)
    cx = W // 2
    lines = [(cfg["title"], ImageFont.truetype(SERIF, 150), 620),
             (cfg["sub"], ImageFont.truetype(SERIF, 72), 810),
             ("10 designs", ImageFont.truetype(SANS, 64), 1080),
             (cfg.get("format_line", "lockscreen + homescreen pairs"),
              ImageFont.truetype(SANS, 64), 1200),
             ("4K Ultra HD  ·  2340 x 5064",
              ImageFont.truetype(SANS, 64), 1320),
             ("instant download", ImageFont.truetype(SANS, 64), 1440)]
    for text, font, ty in lines:
        d.text((cx + 2, ty + 2), text, font=font, fill=(0, 0, 0), anchor="ma")
        d.text((cx, ty), text, font=font, fill=(255, 255, 255), anchor="ma")
    d.line([cx - 160, 1000, cx + 160, 1000], fill=(255, 255, 255), width=3)
    return canvas


def square_crop(img):
    side = min(img.size)
    x, y = (img.width - side) // 2, (img.height - side) // 2
    return img.crop((x, y, x + side, y + side))


def build(pack, cfg):
    out = BASE / pack / "listing-images"
    out.mkdir(exist_ok=True)
    jobs = [("01-cover", full_design(pack, cfg["cover"])),
            ("02-lockscreen", lockscreen(pack, cfg["mockup"]))]
    for i, n in enumerate(cfg["others"], start=3):
        jobs.append((f"{i:02d}-design{n:02d}", full_design(pack, n)))
    jobs.append(("10-info", info_image(pack, cfg)))
    paths = []
    for name, img in jobs:
        p = out / f"{name}.jpg"
        img.save(p, quality=90)
        square_crop(img).save(out / f"{name}-square-preview.jpg", quality=85)
        paths.append(p)
    return paths


if __name__ == "__main__":
    for pack, cfg in PACKS.items():
        for p in build(pack, cfg):
            print(p)
