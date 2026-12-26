"""Composite an iOS home-screen 'setup' screenshot over a wallpaper.

Renders at 2x supersample and downscales to 1170x2532.
Layout constants are in final-resolution coordinates.
"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math
import os

SS = 2  # supersample factor
W, H = 1170, 2532  # final size

LIB = "/usr/share/fonts/truetype/liberation/LiberationSans-{}.ttf"
DJV = "/usr/share/fonts/truetype/dejavu/DejaVuSans{}.ttf"


def font(path_fmt, suffix, size):
    return ImageFont.truetype(path_fmt.format(suffix), int(size * SS))


def F_lib(weight, size):
    return font(LIB, weight, size)


def F_djv(bold, size):
    return font(DJV, "-Bold" if bold else "", size)


# ---------- layout (final coords) ----------
ICON = 178
GRID_X0 = 72
GRID_Y0 = 252
PITCH_X = 281
PITCH_Y = 288
COLS, ROWS = 4, 6
DOCK = (28, H - 300, W - 28, H - 34)  # x0,y0,x1,y1
DOCK_ICON_Y = DOCK[1] + (DOCK[3] - DOCK[1] - ICON) // 2


def grid_positions():
    """Top-left (x, y) of each of the 24 grid icons, row-major."""
    return [
        (GRID_X0 + c * PITCH_X, GRID_Y0 + r * PITCH_Y)
        for r in range(ROWS)
        for c in range(COLS)
    ]


def dock_positions():
    return [(GRID_X0 + c * PITCH_X, DOCK_ICON_Y) for c in range(COLS)]


def sc(box):
    if box and isinstance(box[0], (tuple, list)):
        return [(int(x * SS), int(y * SS)) for x, y in box]
    return [v * SS for v in box]


# ---------- drawing helpers ----------
def vgrad(size, top, bottom):
    """Vertical gradient RGB image of (w,h)."""
    w, h = size
    base = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(h - 1, 1)
        base.putpixel((0, y), tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return base.resize((w, h))


def icon_canvas(bg):
    """bg: PIL image (already ICON*SS square) -> rounded-corner RGBA tile."""
    s = ICON * SS
    tile = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    tile.paste(bg.convert("RGB").resize((s, s)), (0, 0))
    mask = Image.new("L", (s, s), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(40 * SS), fill=255)
    tile.putalpha(mask)
    return tile


def solid(color):
    return Image.new("RGB", (ICON * SS, ICON * SS), color)


def grad(top, bottom):
    return vgrad((ICON * SS, ICON * SS), top, bottom)


def tile_draw(tile):
    return ImageDraw.Draw(tile)


def paste_icon(canvas, tile, x, y):
    canvas.paste(tile, (int(x * SS), int(y * SS)), tile)


# ---------- icon glyphs (each returns a finished tile) ----------
def ic_facetime():
    t = icon_canvas(grad((0x71, 0xdd, 0x63), (0x12, 0xb8, 0x20)))
    d = tile_draw(t)
    s = SS
    d.rounded_rectangle(sc([34, 58, 118, 122]), radius=int(14 * s), fill=(255, 255, 255, 255))
    d.polygon(sc([(124, 78), (150, 62), (150, 118), (124, 102)]), fill=(255, 255, 255, 255))
    return t


def ic_calendar():
    t = icon_canvas(solid((255, 255, 255)))
    d = tile_draw(t)
    d.text((ICON * SS // 2, int(38 * SS)), "SAT", font=F_lib("Bold", 40), fill=(0xfc, 0x3b, 0x30, 255), anchor="mm")
    d.text((ICON * SS // 2, int(118 * SS)), "26", font=F_lib("Regular", 104), fill=(0x1c, 0x1c, 0x1e, 255), anchor="mm")
    return t


def ic_photos():
    t = icon_canvas(solid((255, 255, 255)))
    colors = [(0xf9, 0xd2, 0x45), (0xf5, 0xa3, 0x3a), (0xe8, 0x5a, 0x9c), (0xa0, 0x6c, 0xd8),
              (0x4a, 0x90, 0xd9), (0x3a, 0xb8, 0xb0), (0x6f, 0xc8, 0x5a), (0xc4, 0xd6, 0x3f)]
    cx = cy = ICON * SS // 2
    petal = Image.new("RGBA", (ICON * SS, ICON * SS), (0, 0, 0, 0))
    pd = ImageDraw.Draw(petal)
    pw, pl = int(26 * SS), int(52 * SS)
    pd.ellipse([cx - pw // 2, cy - pl - int(6 * SS), cx + pw // 2, cy - int(6 * SS)], fill=colors[0] + (170,))
    for i, col in enumerate(colors):
        layer = petal if i == 0 else petal.rotate(0)  # placeholder
        p = Image.new("RGBA", (ICON * SS, ICON * SS), (0, 0, 0, 0))
        pdd = ImageDraw.Draw(p)
        pdd.ellipse([cx - pw // 2, cy - pl - int(6 * SS), cx + pw // 2, cy - int(6 * SS)], fill=col + (170,))
        p = p.rotate(-i * 45, resample=Image.BICUBIC, center=(cx, cy))
        t.paste(p, (0, 0), p)
    return t


def ic_camera():
    t = icon_canvas(grad((0xf4, 0xf4, 0xf6), (0xb9, 0xbc, 0xc2)))
    d = tile_draw(t)
    d.rounded_rectangle(sc([26, 62, 152, 124]), radius=int(16 * SS), fill=(0x3a, 0x3a, 0x3c, 255))
    d.rounded_rectangle(sc([66, 48, 112, 64]), radius=int(6 * SS), fill=(0x3a, 0x3a, 0x3c, 255))
    d.ellipse(sc([69, 72, 109, 112]), fill=(0x1c, 0x1c, 0x1e, 255))
    d.ellipse(sc([79, 82, 99, 102]), fill=(0x5a, 0x6a, 0x7a, 255))
    d.ellipse(sc([132, 70, 142, 80]), fill=(0x1c, 0x1c, 0x1e, 255))
    return t


def ic_mail():
    t = icon_canvas(grad((0x2f, 0x7d, 0xf6), (0x1a, 0xc6, 0xfb)))
    d = tile_draw(t)
    d.rounded_rectangle(sc([30, 56, 148, 124]), radius=int(8 * SS), fill=(255, 255, 255, 255))
    d.line(sc([32, 58, 89, 100]), fill=(0x2f, 0x7d, 0xf6, 255), width=int(7 * SS))
    d.line(sc([146, 58, 89, 100]), fill=(0x2f, 0x7d, 0xf6, 255), width=int(7 * SS))
    return t


def ic_clock():
    t = icon_canvas(solid((0x0a, 0x0a, 0x0c)))
    d = tile_draw(t)
    d.ellipse(sc([16, 16, 162, 162]), fill=(255, 255, 255, 255))
    cx = cy = ICON * SS // 2
    for a in range(0, 360, 30):
        r1, r2 = int(66 * SS), int(74 * SS)
        x1 = cx + r1 * math.cos(math.radians(a)); y1 = cy + r1 * math.sin(math.radians(a))
        x2 = cx + r2 * math.cos(math.radians(a)); y2 = cy + r2 * math.sin(math.radians(a))
        d.line([x1, y1, x2, y2], fill=(0x1c, 0x1c, 0x1e, 255), width=int(4 * SS))
    ha, ma = math.radians(-90 + 305), math.radians(-90 + 55)
    d.line([cx, cy, cx + int(42 * SS) * math.cos(ha), cy + int(42 * SS) * math.sin(ha)], fill=(0, 0, 0, 255), width=int(11 * SS))
    d.line([cx, cy, cx + int(62 * SS) * math.cos(ma), cy + int(62 * SS) * math.sin(ma)], fill=(0, 0, 0, 255), width=int(8 * SS))
    sa = math.radians(-90 + 190)
    d.line([cx, cy, cx + int(66 * SS) * math.cos(sa), cy + int(66 * SS) * math.sin(sa)], fill=(0xff, 0x95, 0x00, 255), width=int(4 * SS))
    d.ellipse([cx - int(6 * SS), cy - int(6 * SS), cx + int(6 * SS), cy + int(6 * SS)], fill=(0, 0, 0, 255))
    return t


def ic_maps():
    t = icon_canvas(solid((0xe8, 0xf0, 0xd8)))
    d = tile_draw(t)
    d.rectangle(sc([0, 0, 88, 92]), fill=(0xa8, 0xd5, 0x8f, 255))
    d.rectangle(sc([118, 92, 178, 178]), fill=(0xa8, 0xd5, 0x8f, 255))
    d.line(sc([0, 128, 178, 60]), fill=(0xf9, 0xd2, 0x45, 255), width=int(20 * SS))
    d.line(sc([40, 178, 96, 0]), fill=(255, 255, 255, 255), width=int(13 * SS))
    d.line(sc([0, 44, 178, 128]), fill=(255, 255, 255, 255), width=int(11 * SS))
    d.line(sc([128, 0, 160, 178]), fill=(0x8e, 0xc8, 0xf0, 255), width=int(15 * SS))
    px, py = int(84 * SS), int(58 * SS)
    d.ellipse([px - int(17 * SS), py - int(17 * SS), px + int(17 * SS), py + int(17 * SS)], fill=(0xfc, 0x3b, 0x30, 255))
    d.polygon([(px - int(13 * SS), py + int(11 * SS)), (px + int(13 * SS), py + int(11 * SS)), (px, py + int(32 * SS))], fill=(0xfc, 0x3b, 0x30, 255))
    d.ellipse([px - int(7 * SS), py - int(7 * SS), px + int(7 * SS), py + int(7 * SS)], fill=(255, 255, 255, 255))
    return t


def ic_weather():
    t = icon_canvas(grad((0x1f, 0x5c, 0xc8), (0x4a, 0x9a, 0xf5)))
    d = tile_draw(t)
    d.ellipse(sc([38, 34, 92, 88]), fill=(0xff, 0xd6, 0x0a, 255))
    for cx, cy, r in [(92, 108, 30), (120, 100, 24), (66, 112, 22)]:
        d.ellipse(sc([cx - r, cy - r, cx + r, cy + r]), fill=(255, 255, 255, 255))
    d.rectangle(sc([62, 100, 148, 126]), fill=(255, 255, 255, 255))
    return t


def ic_notes():
    t = icon_canvas(solid((255, 255, 255)))
    d = tile_draw(t)
    d.rectangle(sc([0, 0, 178, 46]), fill=(0xf9, 0xd2, 0x45, 255))
    for i, y in enumerate([76, 106, 136]):
        d.line(sc([24, y, 154, y]), fill=(0xc7, 0xc7, 0xcc, 255), width=int(6 * SS))
    return t


def ic_reminders():
    t = icon_canvas(solid((255, 255, 255)))
    d = tile_draw(t)
    for i, (col, y) in enumerate([((0xff, 0x95, 0x00), 46), ((0x0a, 0x84, 0xff), 90), ((0x8e, 0x8e, 0x93), 134)]):
        d.ellipse(sc([26, y - 13, 52, y + 13]), fill=col + (255,))
        d.line(sc([66, y, 156, y]), fill=(0xc7, 0xc7, 0xcc, 255), width=int(7 * SS))
    return t


def ic_podcasts():
    t = icon_canvas(grad((0xb5, 0x5c, 0xe8), (0x5e, 0x2e, 0xe0)))
    d = tile_draw(t)
    cx = ICON * SS // 2
    d.ellipse(sc([64, 34, 114, 84]), outline=(255, 255, 255, 255), width=int(9 * SS))
    d.ellipse(sc([78, 48, 100, 70]), fill=(255, 255, 255, 255))
    for r in [30, 44]:
        d.arc(sc([89 - r, 92 - r, 89 + r, 92 + r]), start=300, end=60, fill=(255, 255, 255, 255), width=int(8 * SS))
        d.arc(sc([89 - r, 92 - r, 89 + r, 92 + r]), start=120, end=240, fill=(255, 255, 255, 255), width=int(8 * SS))
    d.rounded_rectangle(sc([81, 96, 97, 148]), radius=int(8 * SS), fill=(255, 255, 255, 255))
    return t


def ic_appstore():
    t = icon_canvas(grad((0x1a, 0xc8, 0xfb), (0x1a, 0x62, 0xf5)))
    d = tile_draw(t)
    w = int(13 * SS)
    d.line(sc([48, 122, 89, 52]), fill=(255, 255, 255, 255), width=w)
    d.line(sc([89, 52, 130, 122]), fill=(255, 255, 255, 255), width=w)
    d.line(sc([60, 102, 118, 102]), fill=(255, 255, 255, 255), width=w)
    return t


def ic_health():
    t = icon_canvas(solid((255, 255, 255)))
    d = tile_draw(t)
    d.text((ICON * SS // 2, int(92 * SS)), "♥", font=F_djv(True, 118), fill=(0xfc, 0x3b, 0x30, 255), anchor="mm")
    return t


def ic_wallet():
    t = icon_canvas(solid((0x0a, 0x0a, 0x0c)))
    d = tile_draw(t)
    cols = [(0xf9, 0xd2, 0x45), (0xff, 0x9f, 0x0a), (0xff, 0x37, 0x5f), (0x0a, 0x84, 0xff), (0x30, 0xd1, 0x58)]
    for i, col in enumerate(cols):
        x0 = 26 + i * 25
        d.rounded_rectangle(sc([x0, 34, x0 + 21, 78]), radius=int(8 * SS), fill=col + (255,))
    d.rounded_rectangle(sc([26, 62, 152, 146]), radius=int(14 * SS), fill=(0x1c, 0x1c, 0x1e, 255))
    return t


def ic_stocks():
    t = icon_canvas(solid((0x0a, 0x0a, 0x0c)))
    d = tile_draw(t)
    pts = sc([(28, 108), (58, 78), (82, 96), (108, 52), (150, 66)])
    d.line(pts, fill=(255, 255, 255, 255), width=int(8 * SS), joint="curve")
    d.ellipse(sc([140, 56, 160, 76]), fill=(0x0a, 0x84, 0xff, 255))
    d.line(sc([28, 140, 150, 140]), fill=(0x48, 0x48, 0x4a, 255), width=int(5 * SS))
    return t


def ic_books():
    t = icon_canvas(grad((0xfc, 0xb2, 0x3c), (0xf6, 0x7d, 0x1c)))
    d = tile_draw(t)
    d.polygon(sc([(89, 62), (52, 46), (30, 54), (30, 124), (52, 116), (89, 130)]), fill=(255, 255, 255, 255))
    d.polygon(sc([(89, 62), (126, 46), (148, 54), (148, 124), (126, 116), (89, 130)]), fill=(255, 255, 255, 255))
    d.line(sc([89, 62, 89, 130]), fill=(0xf6, 0x7d, 0x1c, 255), width=int(5 * SS))
    return t


def ic_calculator():
    t = icon_canvas(solid((0x1c, 0x1c, 0x1e)))
    d = tile_draw(t)
    for r in range(3):
        for c in range(4):
            x, y = 34 + c * 30, 40 + r * 34
            col = (0xff, 0x9f, 0x0a, 255) if c == 3 else (0xf2, 0xf2, 0xf7, 255)
            d.rounded_rectangle(sc([x, y, x + 22, y + 24]), radius=int(6 * SS), fill=col)
    return t


def ic_voicememos():
    t = icon_canvas(solid((255, 255, 255)))
    d = tile_draw(t)
    bars = [16, 30, 52, 78, 58, 88, 62, 34, 20]
    x = 26
    for i, hgt in enumerate(bars):
        col = (0xfc, 0x3b, 0x30, 255) if i == 4 else (0x3a, 0x3a, 0x3c, 255)
        d.rounded_rectangle(sc([x, 89 - hgt // 2, x + 9, 89 + hgt // 2]), radius=int(4 * SS), fill=col)
        x += 15
    return t


def ic_contacts():
    t = icon_canvas(grad((0xd8, 0xd8, 0xdd), (0xa8, 0xa8, 0xae)))
    d = tile_draw(t)
    d.ellipse(sc([64, 36, 114, 86]), fill=(0xf2, 0xf2, 0xf7, 255))
    d.pieslice(sc([34, 84, 144, 178]), start=180, end=360, fill=(0xf2, 0xf2, 0xf7, 255))
    return t


def ic_home():
    t = icon_canvas(grad((0xff, 0xc2, 0x3d), (0xfc, 0x7d, 0x1c)))
    d = tile_draw(t)
    d.polygon(sc([(89, 34), (28, 84), (150, 84)]), fill=(255, 255, 255, 255))
    d.rounded_rectangle(sc([48, 82, 130, 146]), radius=int(4 * SS), fill=(255, 255, 255, 255))
    return t


def ic_files():
    t = icon_canvas(solid((255, 255, 255)))
    d = tile_draw(t)
    d.rounded_rectangle(sc([26, 62, 152, 132]), radius=int(10 * SS), fill=(0x0a, 0x84, 0xff, 255))
    d.rounded_rectangle(sc([26, 48, 88, 74]), radius=int(10 * SS), fill=(0x0a, 0x84, 0xff, 255))
    d.rectangle(sc([26, 64, 152, 76]), fill=(0x0a, 0x84, 0xff, 255))
    return t


def ic_settings():
    t = icon_canvas(solid((0xe9, 0xe9, 0xee)))
    cx = cy = ICON * SS // 2
    gear = Image.new("RGBA", (ICON * SS, ICON * SS), (0, 0, 0, 0))
    gd = ImageDraw.Draw(gear)
    for i in range(8):
        g2 = Image.new("RGBA", (ICON * SS, ICON * SS), (0, 0, 0, 0))
        g2d = ImageDraw.Draw(g2)
        g2d.rounded_rectangle(sc([79, 12, 99, 52]), radius=int(8 * SS), fill=(0x8e, 0x8e, 0x93, 255))
        g2 = g2.rotate(-i * 45, resample=Image.BICUBIC, center=(cx, cy))
        gear.paste(g2, (0, 0), g2)
    gd = ImageDraw.Draw(gear)
    gd.ellipse(sc([30, 30, 148, 148]), fill=(0x8e, 0x8e, 0x93, 255))
    gd.ellipse(sc([58, 58, 120, 120]), fill=(0xd1, 0xd1, 0xd6, 255))
    gd.ellipse(sc([74, 74, 104, 104]), fill=(0x63, 0x63, 0x68, 255))
    t.paste(gear, (0, 0), gear)
    return t


def ic_findmy():
    t = icon_canvas(grad((0x6f, 0xe3, 0x6a), (0x12, 0xb8, 0x20)))
    d = tile_draw(t)
    d.ellipse(sc([40, 40, 138, 138]), outline=(255, 255, 255, 255), width=int(11 * SS))
    d.ellipse(sc([76, 76, 102, 102]), fill=(255, 255, 255, 255))
    d.ellipse(sc([118, 52, 138, 72]), fill=(0x0a, 0x84, 0xff, 255))
    return t


def ic_itunes():
    t = icon_canvas(grad((0xfc, 0x5c, 0x8a), (0xb0, 0x3a, 0xe0)))
    d = tile_draw(t)
    cx, cy, r = ICON * SS // 2, ICON * SS // 2, int(58 * SS)
    pts = []
    for i in range(10):
        ang = math.radians(-90 + i * 36)
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=(255, 255, 255, 255))
    return t


def ic_phone():
    t = icon_canvas(grad((0x71, 0xdd, 0x63), (0x12, 0xb8, 0x20)))
    d = tile_draw(t)
    d.text((ICON * SS // 2, int(92 * SS)), "☎", font=F_djv(False, 104), fill=(255, 255, 255, 255), anchor="mm")
    return t


def ic_safari():
    t = icon_canvas(solid((255, 255, 255)))
    d = tile_draw(t)
    d.ellipse(sc([14, 14, 164, 164]), outline=(0xd1, 0xd1, 0xd6, 255), width=int(4 * SS))
    d.polygon(sc([(89, 40), (104, 89), (74, 89)]), fill=(0xfc, 0x3b, 0x30, 255))
    d.polygon(sc([(89, 138), (74, 89), (104, 89)]), fill=(0xe8, 0xe8, 0xed, 255))
    return t


def ic_messages():
    t = icon_canvas(grad((0x67, 0xe0, 0x5f), (0x0e, 0xc7, 0x28)))
    d = tile_draw(t)
    d.ellipse(sc([30, 44, 148, 118]), fill=(255, 255, 255, 255))
    d.polygon(sc([(58, 108), (58, 140), (92, 112)]), fill=(255, 255, 255, 255))
    return t


def ic_music():
    t = icon_canvas(grad((0xfc, 0x6a, 0x85), (0xfa, 0x23, 0x3b)))
    d = tile_draw(t)
    d.text((ICON * SS // 2, int(90 * SS)), "♪", font=F_djv(True, 116), fill=(255, 255, 255, 255), anchor="mm")
    return t


GRID_APPS = [
    ("FaceTime", ic_facetime), ("Calendar", ic_calendar), ("Photos", ic_photos), ("Camera", ic_camera),
    ("Mail", ic_mail), ("Clock", ic_clock), ("Maps", ic_maps), ("Weather", ic_weather),
    ("Notes", ic_notes), ("Reminders", ic_reminders), ("Podcasts", ic_podcasts), ("App Store", ic_appstore),
    ("Health", ic_health), ("Wallet", ic_wallet), ("Stocks", ic_stocks), ("Books", ic_books),
    ("Calculator", ic_calculator), ("Voice Memos", ic_voicememos), ("Contacts", ic_contacts), ("Home", ic_home),
    ("Files", ic_files), ("Settings", ic_settings), ("Find My", ic_findmy), ("Store", ic_itunes),
]
DOCK_APPS = [ic_phone, ic_safari, ic_messages, ic_music]


# ---------- screen furniture ----------
def draw_status_bar(img):
    d = ImageDraw.Draw(img)
    # Dynamic Island
    iw, ih = int(340 * SS), int(92 * SS)
    x0 = (W * SS - iw) // 2
    d.rounded_rectangle([x0, int(30 * SS), x0 + iw, int(30 * SS) + ih], radius=ih // 2, fill=(0, 0, 0, 255))
    d.ellipse([x0 + iw - int(72 * SS), int(58 * SS), x0 + iw - int(38 * SS), int(92 * SS)], fill=(0x14, 0x18, 0x24, 255))
    # time
    d.text((int(112 * SS), int(76 * SS)), "9:41", font=F_lib("Bold", 54), fill=(255, 255, 255, 255), anchor="lm")
    # right cluster: signal bars, 5G, wifi, battery
    bx = W - 92  # battery right edge (final coords)
    bw, bh = 54, 27
    by = 76 - bh // 2
    d.rounded_rectangle(sc([bx - bw, by, bx, by + bh]), radius=int(8 * SS), outline=(255, 255, 255, 200), width=int(3 * SS))
    d.rounded_rectangle(sc([bx - bw + 4, by + 4, bx - 14, by + bh - 4]), radius=int(4 * SS), fill=(255, 255, 255, 255))
    d.rectangle(sc([bx + 3, by + 8, bx + 7, by + bh - 8]), fill=(255, 255, 255, 200))
    # wifi arcs
    wx, wy = bx - bw - 52, 84
    for r in (26, 18, 10):
        d.arc(sc([wx - r, wy - r, wx + r, wy + r]), start=225, end=315, fill=(255, 255, 255, 255), width=int(5 * SS))
    d.ellipse(sc([wx - 3, wy - 3, wx + 3, wy + 3]), fill=(255, 255, 255, 255))
    d.text((int((wx - 40) * SS), int(76 * SS)), "5G", font=F_lib("Bold", 36), fill=(255, 255, 255, 255), anchor="rm")
    # signal bars
    sx = wx - 158
    for i, hgt in enumerate([14, 22, 30, 38]):
        x = sx + i * 13
        d.rounded_rectangle(sc([x, 92 - hgt, x + 8, 92]), radius=int(3 * SS), fill=(255, 255, 255, 255))


def draw_dock(img):
    region = img.crop(sc(DOCK)).filter(ImageFilter.GaussianBlur(radius=18 * SS))
    region = Image.blend(region, Image.new("RGBA", region.size, (255, 255, 255, 255)), 0.28)
    mask = Image.new("L", region.size, 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([0, 0, region.size[0] - 1, region.size[1] - 1], radius=int(58 * SS), fill=255)
    img.paste(region, (int(DOCK[0] * SS), int(DOCK[1] * SS)), mask)


def draw_page_dots(img):
    d = ImageDraw.Draw(img)
    cy = DOCK[1] - 38
    for i in range(3):
        cx = W // 2 + (i - 1) * 26
        col = (255, 255, 255, 255) if i == 1 else (255, 255, 255, 110)
        r = 8
        d.ellipse(sc([cx - r, cy - r, cx + r, cy + r]), fill=col)


def draw_label(img, cx, y, text):
    d = ImageDraw.Draw(img)
    f = F_lib("Regular", 33)
    d.text((int(cx * SS) + SS, int(y * SS) + SS), text, font=f, fill=(0, 0, 0, 90), anchor="ma")
    d.text((int(cx * SS), int(y * SS)), text, font=f, fill=(255, 255, 255, 255), anchor="ma")


def build(wallpaper_path, out_path):
    wp = Image.open(wallpaper_path).convert("RGB")
    # center-crop wallpaper to 1170x2532 aspect, then scale to canvas
    target_ratio = W / H
    wr = wp.width / wp.height
    if wr > target_ratio:
        nw = int(wp.height * target_ratio)
        x0 = (wp.width - nw) // 2
        wp = wp.crop((x0, 0, x0 + nw, wp.height))
    else:
        nh = int(wp.width / target_ratio)
        y0 = (wp.height - nh) // 2
        wp = wp.crop((0, y0, wp.width, y0 + nh))
    img = wp.resize((W * SS, H * SS), Image.LANCZOS).convert("RGBA")

    draw_dock(img)
    draw_page_dots(img)
    draw_status_bar(img)

    for (name, fn), (x, y) in zip(GRID_APPS, grid_positions()):
        paste_icon(img, fn(), x, y)
        draw_label(img, x + ICON // 2, y + ICON + 10, name)
    for fn, (x, y) in zip(DOCK_APPS, dock_positions()):
        paste_icon(img, fn(), x, y)

    # home indicator
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(sc([W // 2 - 210, H - 20, W // 2 + 210, H - 10]), radius=int(5 * SS), fill=(255, 255, 255, 220))

    out = img.convert("RGB").resize((W, H), Image.LANCZOS)
    out.save(out_path, quality=92)
    return out_path


if __name__ == "__main__":
    import sys
    build(sys.argv[1], sys.argv[2])
    print("wrote", sys.argv[2], os.path.getsize(sys.argv[2]))
