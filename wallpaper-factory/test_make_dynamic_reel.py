import numpy as np
from PIL import Image

from make_dynamic_reel import (ease_out_cubic, focal_point, letter_alpha,
                               onset_times, render_frame, snap_cuts,
                               view_rect)


def test_ease_bounds():
    assert ease_out_cubic(0) == 0 and ease_out_cubic(1) == 1
    assert ease_out_cubic(-1) == 0 and ease_out_cubic(2) == 1
    assert ease_out_cubic(0.5) > 0.5  # fast start


def test_letter_stagger():
    assert letter_alpha(0.0, 0, 7) == 0
    assert letter_alpha(3.0, 6, 7) == 1
    # earlier letters appear before later ones
    assert letter_alpha(1.0, 0, 7) > letter_alpha(1.0, 6, 7)


def test_focal_finds_bright_subject():
    img = Image.new("RGB", (1170, 2532), (10, 10, 10))
    px = np.asarray(img).copy()
    px[1800:2100, 450:720] = 220
    fx, fy = focal_point(Image.fromarray(px))
    assert 0.35 < fx < 0.65 and fy > 0.6


def test_view_rect_aspect_and_clamp():
    for zoom in (1.0, 1.45, 2.15):
        x0, y0, x1, y1 = view_rect(1170, 2532, 0.5, 0.95, zoom)
        assert abs((x1 - x0) / (y1 - y0) - 1064 / 1904) < 1e-6
        assert 0 <= x0 and x1 <= 1170 and 0 <= y0 and y1 <= 2532
    # higher zoom = smaller rect
    a = view_rect(1170, 2532, 0.5, 0.7, 1.0)
    b = view_rect(1170, 2532, 0.5, 0.7, 2.0)
    assert (b[2] - b[0]) < (a[2] - a[0])


def test_snap_cuts_to_onsets():
    cuts = snap_cuts([2.8, 5.0, 7.4, 11.1])
    assert cuts == [2.8, 7.4, 11.1]
    assert snap_cuts([]) == [3.0, 7.0, 11.0]


def test_onset_detection():
    rate = 22050
    sig = np.zeros(rate * 4, dtype=np.float32)
    sig[rate * 2:rate * 2 + 2000] = 0.8   # burst at 2s
    peaks = onset_times(sig, rate)
    assert any(abs(p - 2.0) < 0.15 for p in peaks)


def test_render_frame_size_and_motion():
    img = Image.new("RGB", (1170, 2532), (15, 14, 12))
    px = np.asarray(img).copy()
    px[1700:2150, 420:750] = 200
    src = Image.fromarray(px)
    cuts = [3.0, 7.0, 11.0]
    f0 = np.asarray(render_frame(src, 0.5, 0.76, 0.2, cuts, "let go."))
    f1 = np.asarray(render_frame(src, 0.5, 0.76, 2.8, cuts, "let go."))
    f2 = np.asarray(render_frame(src, 0.5, 0.76, 13.5, cuts, "let go."))
    assert f0.shape == (1904, 1064, 3)
    # frames genuinely differ (push-in + text), not static
    assert np.abs(f0.astype(int) - f1.astype(int)).mean() > 1.0
    assert np.abs(f1.astype(int) - f2.astype(int)).mean() > 1.0
