"""Combined slider-gap locator: whiteness + gradient perimeter matching.
Usage: python3 gapfind.py puzzle_bg.jpg puzzle_piece.png BAND_Y
Prints best panel-left and diagnostics."""
import json
import sys

from PIL import Image


def main():
    bg_path, piece_path, band = sys.argv[1], sys.argv[2], int(sys.argv[3])
    bgc = Image.open(bg_path).convert("RGB")
    bg = bgc.convert("L")
    piece = Image.open(piece_path).convert("RGBA")
    W, H = bg.size
    bp = bg.load()
    pp = piece.load()
    pw, ph = piece.size
    mask = {(x, y) for y in range(ph) for x in range(pw) if pp[x, y][3] > 100}
    perim = [(x, y) for (x, y) in mask
             if any((x + dx, y + dy) not in mask
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    if not perim:
        print(json.dumps({"error": "empty_piece"}))
        return

    def white(x, y):
        r, g, b = bgc.getpixel((x, y))
        return r > 215 and g > 215 and b > 215

    def grad(x, y):
        if x <= 0 or y <= 0 or x >= W - 1 or y >= H - 1:
            return 0
        return abs(bp[x + 1, y] - bp[x - 1, y]) + abs(bp[x, y + 1] - bp[x, y - 1])

    rows = []
    for L in range(0, W - pw + 1):
        wh = sum(1 for (x, y) in perim
                 if 0 <= L + x < W and 0 <= band + y < H
                 and white(L + x, band + y)) / len(perim)
        gr = sum(grad(L + x, band + y) for (x, y) in perim
                 if 0 <= L + x < W and 0 <= band + y < H) / len(perim)
        rows.append((L, wh, gr))
    maxwh = max(r[1] for r in rows) or 1
    maxgr = max(r[2] for r in rows) or 1
    scored = sorted(((r[1] / maxwh + r[2] / maxgr, r[0], r[1], r[2])
                     for r in rows), reverse=True)
    top = [{"L": L, "combined": round(c, 3), "white": round(w, 3),
            "grad": round(g, 1)} for c, L, w, g in scored[:5]]
    print(json.dumps({"best": top[0]["L"], "top": top}))


if __name__ == "__main__":
    main()
