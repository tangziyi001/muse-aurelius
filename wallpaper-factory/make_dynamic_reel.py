#!/usr/bin/env python3
"""Dynamic zen Reel renderer (2026-12-23, replaces static slow-zoom).

15s / 30fps / 1080x1920 (content 1064x1904 + 8px black pad, bt709 —
the anti-green-line recipe). Structure:
  0-3s   hook: fast ease-out push-in, big serif phrase letters fade in
         one by one, light sweep crosses the frame
  cut    subject close-up, slow drift, fg/bg parallax counter-move
  cut    whitespace/text zone, slow pan, phrase reappears small
  cut    full frame, slow push, Comment "calm" fades in
Cuts snap to music onsets near 3/7/11s. Audio is taken from the static
version (same track/credit) or an mp3 from the royalty-free library.
"""
import argparse
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1064, 1904          # content size; padded to 1080x1920 in ffmpeg
FPS, DUR = 24, 15.0
FONT_CANDIDATES = [
    Path.home() / "workspace/instagram-setup/wallpaper-art/l23-zen-minimal/CormorantGaramond-Medium.ttf",
    Path("/usr/share/fonts/truetype/noto/NotoSerif-Light.ttf"),
    Path("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"),
]


def ease_out_cubic(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def ease_inout(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def letter_alpha(t, idx, n, start=0.25, span=1.9, fade=0.45):
    """Alpha 0..1 for letter idx at time t (staggered fade-in)."""
    if n <= 1:
        onset = start
    else:
        onset = start + span * idx / (n - 1)
    return min(max((t - onset) / fade, 0.0), 1.0)


def focal_point(img):
    """Saliency centroid (normalized x,y): gradient energy + deviation
    from the corner background colour. Falls back to lower-centre."""
    small = img.convert("RGB").resize((146, 316))
    a = np.asarray(small).astype(np.float32)
    gray = a.mean(axis=2)
    gx = np.abs(np.diff(gray, axis=1, prepend=gray[:, :1]))
    gy = np.abs(np.diff(gray, axis=0, prepend=gray[:1, :]))
    corners = np.concatenate([a[:20, :20].reshape(-1, 3), a[:20, -20:].reshape(-1, 3),
                              a[-20:, :20].reshape(-1, 3), a[-20:, -20:].reshape(-1, 3)])
    bg = np.median(corners, axis=0)
    dev = np.abs(a - bg).mean(axis=2)
    sal = gx + gy + 0.6 * dev
    sal[:25, :] *= 0.2          # clock zone rarely holds the subject
    total = sal.sum()
    if total <= 0:
        return 0.5, 0.72
    ys, xs = np.mgrid[0:sal.shape[0], 0:sal.shape[1]]
    return float((sal * xs).sum() / total / sal.shape[1]), \
        float((sal * ys).sum() / total / sal.shape[0])


def view_rect(src_w, src_h, fx, fy, zoom):
    """Crop rect (x0,y0,x1,y1) in source coords, aspect W:H, centred on
    focal point at given zoom (1.0 = widest full-frame view)."""
    aspect = W / H
    base_w = min(src_w, src_h * aspect)
    w = base_w / zoom
    h = w / aspect
    cx, cy = fx * src_w, fy * src_h
    x0 = min(max(cx - w / 2, 0), src_w - w)
    y0 = min(max(cy - h / 2, 0), src_h - h)
    return x0, y0, x0 + w, y0 + h


def decode_audio_wav(src, tmp):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src),
                    "-vn", "-ac", "1", "-ar", "22050", str(tmp)],
                   check=True)
    with wave.open(str(tmp)) as wf:
        n, rate = wf.getnframes(), wf.getframerate()
        data = np.frombuffer(wf.readframes(n), dtype=np.int16).astype(np.float32)
    return data / 32768.0, rate


def onset_times(samples, rate):
    hop = int(rate * 0.02)
    frames = len(samples) // hop
    rms = np.sqrt(np.mean(samples[:frames * hop].reshape(frames, hop) ** 2, axis=1))
    onset = np.maximum(np.diff(rms, prepend=rms[0]), 0)
    onset = np.convolve(onset, np.ones(5) / 5, mode="same")
    peaks = []
    thresh = onset.mean() + 0.8 * onset.std()
    for i in range(2, frames - 2):
        if onset[i] > thresh and onset[i] == onset[i - 2:i + 3].max():
            peaks.append(i * hop / rate)
    return peaks


def snap_cuts(peaks, targets=(3.0, 7.0, 11.0), window=0.7):
    cuts = []
    for t in targets:
        near = [p for p in peaks if abs(p - t) <= window]
        cuts.append(min(near, key=lambda p: abs(p - t)) if near else t)
    return cuts


def load_font(size):
    for p in FONT_CANDIDATES:
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def text_color(img, y_frac):
    """Warm white on dark grounds, deep brown on light grounds."""
    zone = img.crop((0, int(img.height * (y_frac - 0.06)),
                     img.width, int(img.height * (y_frac + 0.06))))
    lum = np.asarray(zone.convert("L")).mean()
    return (245, 238, 226) if lum < 110 else (52, 44, 36)


def draw_phrase(frame, phrase, t, y_frac, size, stagger=True, base_alpha=1.0):
    font = load_font(size)
    color = text_color(frame, y_frac)
    widths = [frame_draw_width(frame, ch, font) for ch in phrase]
    total = sum(widths)
    x = (W - total) / 2
    y = H * y_frac
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    for i, ch in enumerate(phrase):
        a = letter_alpha(t, i, len(phrase)) if stagger else 1.0
        rise = (1 - ease_out_cubic(a)) * 14
        if ch != " " and a > 0:
            d.text((x, y + rise), ch, font=font,
                   fill=color + (int(255 * a * base_alpha),))
        x += widths[i]
    return Image.alpha_composite(frame.convert("RGBA"), overlay).convert("RGB")


def frame_draw_width(frame, ch, font):
    d = ImageDraw.Draw(frame)
    return d.textlength(ch, font=font)


def render_frame(src, fx, fy, t, cuts, phrase):
    c1, c2, c3 = cuts
    if t < c1:                                   # hook push-in
        p = ease_out_cubic(t / c1)
        zoom = 1.03 + 0.42 * p
        cx, cy = fx, fy
        drift = 0.0
    elif t < c2:                                 # subject close-up
        p = (t - c1) / (c2 - c1)
        zoom = 1.72 - 0.15 * ease_inout(p)
        cx, cy = fx, fy
        drift = (p - 0.5) * 10
    elif t < c3:                                 # whitespace zone pan
        p = (t - c2) / (c3 - c2)
        zoom = 1.30
        cx = fx
        cy = 0.36 + 0.20 * ease_inout(p)
        drift = 0.0
    else:                                        # full frame settle
        p = (t - c3) / (DUR - c3)
        zoom = 1.02 + 0.07 * ease_inout(p)
        cx, cy = fx, fy
        drift = 0.0

    rect = view_rect(src.width, src.height, cx, cy, zoom)
    fg = src.crop([round(v) for v in rect]).resize((W, H), Image.LANCZOS)
    # parallax: blurred wider background counter-moving behind a soft
    # radial-masked foreground (mask/band/grain computed at low res)
    bg_rect = view_rect(src.width, src.height, cx, cy, zoom * 0.90)
    bg = src.crop([round(v) for v in bg_rect]).resize((W // 4, H // 4),
                                                       Image.BILINEAR)
    bg = bg.filter(ImageFilter.GaussianBlur(2)).resize((W, H), Image.BILINEAR)
    fxp = (fx * src.width - rect[0]) / (rect[2] - rect[0])
    fyp = (fy * src.height - rect[1]) / (rect[3] - rect[1])
    mw, mh = W // 4, H // 4
    yy, xx = np.mgrid[0:mh, 0:mw].astype(np.float32)
    dist = np.sqrt(((xx / mw - fxp) / 0.45) ** 2 + ((yy / mh - fyp) / 0.30) ** 2)
    mask = (np.clip(1.1 - dist, 0, 1) ** 1.5 * 255).astype(np.uint8)
    mask_img = Image.fromarray(mask).resize((W, H), Image.BILINEAR)
    shift = int(round(drift * 0.25 + 2 * np.sin(t * 0.55)))

    def shifted(img, dx):
        canvas = Image.new("RGB", (W, H))
        canvas.paste(img, (dx, 0))
        return canvas

    frame = Image.composite(shifted(fg, shift), shifted(bg, -shift // 2),
                            mask_img)
    comp = np.asarray(frame).astype(np.float32)
    # light sweep: diagonal warm band crossing during hook + close-up
    sweep_p = (t % 7.0) / 7.0
    band_c = -0.3 + 1.6 * sweep_p
    band = np.exp(-(((xx / mw + yy / mh * 0.35) - band_c) ** 2) / 0.03)
    # living grain, combined with band into one low-res additive layer
    rng = np.random.default_rng(int(t * FPS) + 7)
    grain = rng.normal(0, 2.6, (mh, mw)).astype(np.float32)
    add = band[..., None] * np.array([13, 11, 7], dtype=np.float32) \
        + grain[..., None]
    add_img = Image.fromarray(
        np.clip(add + 128, 0, 255).astype(np.uint8)).resize(
        (W, H), Image.BILINEAR)
    comp += np.asarray(add_img).astype(np.float32) - 128
    frame = Image.fromarray(np.clip(comp, 0, 255).astype(np.uint8))

    if phrase and t < c2:                        # big hook phrase
        fade = 1.0 if t < c1 else max(0.0, 1 - (t - c1) / 0.8)
        if fade > 0:
            frame = draw_phrase(frame, phrase, t, 0.30, 92,
                                stagger=True, base_alpha=fade)
    if phrase and c2 <= t < c3:                  # small phrase in whitespace
        a = min((t - c2) / 0.8, 1.0)
        frame = draw_phrase(frame, phrase, 99, 0.24, 54,
                            stagger=False, base_alpha=a)
    if t >= c3:                                  # comment prompt
        a = min(max((t - c3 - 0.5) / 1.0, 0.0), 1.0)
        if a > 0:
            frame = draw_phrase(frame, 'Comment "calm"', 99, 0.80, 58,
                                stagger=False, base_alpha=a)
    return frame


def render(image_path, phrase, audio_src, out_path, audio_start=0.0):
    src = Image.open(image_path).convert("RGB")
    src = src.crop((4, 4, src.width - 4, src.height - 4))   # inner-crop 4px
    if src.width > 1400:
        src = src.resize((1400, round(src.height * 1400 / src.width)),
                         Image.LANCZOS)
    fx, fy = focal_point(src)
    tmp_wav = Path("/tmp") / f"dyn_{Path(out_path).stem}.wav"
    samples, rate = decode_audio_wav(audio_src, tmp_wav)
    seg = samples[int(audio_start * rate):int((audio_start + DUR + 1) * rate)]
    cuts = snap_cuts(onset_times(seg, rate))
    print(f"{Path(out_path).name}: focal=({fx:.2f},{fy:.2f}) cuts="
          f"{[round(c, 2) for c in cuts]}", file=sys.stderr)

    cmd = ["ffmpeg", "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-",
           "-ss", str(audio_start), "-t", str(DUR), "-i", str(audio_src),
           "-filter_complex",
           "[0:v]pad=1080:1920:8:8:black,format=yuv420p[v];"
           "[1:a]afade=t=in:d=0.6,afade=t=out:st=13.2:d=1.8,volume=0.9[a]",
           "-map", "[v]", "-map", "[a]",
           "-c:v", "libx264", "-preset", "medium", "-crf", "18",
           "-color_primaries", "bt709", "-color_trc", "bt709",
           "-colorspace", "bt709", "-color_range", "tv",
           "-c:a", "aac", "-b:a", "160k", "-t", str(DUR), str(out_path)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        frame = render_frame(src, fx, fy, i / FPS, cuts, phrase)
        proc.stdin.write(np.asarray(frame).tobytes())
    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed for {out_path}")
    return cuts


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("phrase")
    ap.add_argument("audio")
    ap.add_argument("out")
    ap.add_argument("--audio-start", type=float, default=0.0)
    a = ap.parse_args()
    render(a.image, a.phrase, a.audio, a.out, a.audio_start)
