import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image

import process_batch07 as p


def test_winners_count_and_scores_above_gate():
    assert len(p.WINNERS) == 4
    for _, slug, score in p.WINNERS:
        assert score > 9.0, slug


def test_winner_numbering_continues_from_26():
    nums = [int(slug.split("-")[1]) for _, slug, _ in p.WINNERS]
    assert nums == [27, 28, 29, 30]


def test_winner_raw_files_exist():
    for raw_path, slug, _ in p.WINNERS:
        assert os.path.exists(raw_path), slug


def test_target_size():
    assert p.TARGET == (2340, 5064)


def test_brighten_clamps_and_raises():
    im = Image.new("L", (2, 2), 100)
    out = p.brighten(im)
    assert list(out.getdata()) == [125] * 4
    im2 = Image.new("L", (1, 1), 250)
    assert list(p.brighten(im2).getdata()) == [255]


def test_mean_brightness_black_white():
    assert p.mean_brightness(Image.new("RGB", (8, 8), (0, 0, 0))) == 0.0
    assert p.mean_brightness(Image.new("RGB", (8, 8), (255, 255, 255))) == 255.0
