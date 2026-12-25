import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from process_batch06 import mean_brightness, brighten, WINNERS, TARGET


def test_mean_brightness_black():
    assert mean_brightness(Image.new("RGB", (10, 10), (0, 0, 0))) == 0.0


def test_mean_brightness_white():
    assert mean_brightness(Image.new("RGB", (10, 10), (255, 255, 255))) == 255.0


def test_brighten_lifts_and_clamps():
    im = Image.new("RGB", (2, 2), (100, 200, 250))
    out = brighten(im, 1.25)
    assert out.getpixel((0, 0)) == (125, 250, 255)


def test_winners_unique_and_numbered_from_21():
    slugs = [w[1] for w in WINNERS]
    assert len(set(slugs)) == len(slugs)
    nums = sorted(int(s.split("-")[1]) for s in slugs)
    assert nums == [21, 22, 23, 24, 25, 26]


def test_all_scores_above_gate():
    assert all(w[2] > 9.0 for w in WINNERS)


def test_target_is_pool_standard():
    assert TARGET == (2340, 5064)
