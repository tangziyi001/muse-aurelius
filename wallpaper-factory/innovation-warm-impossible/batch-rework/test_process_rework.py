import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import process_rework as pr


def test_winners_five_and_scores_above_gate():
    assert len(pr.WINNERS) == 5
    for _, slug, score in pr.WINNERS:
        assert score > 9.0, slug


def test_winner_slugs_are_new_numbers_31_to_35():
    nums = sorted(int(slug.split("-")[1]) for _, slug, _ in pr.WINNERS)
    assert nums == [31, 32, 33, 34, 35]


def test_no_banned_motifs_in_winners():
    banned = ("whale", "squirrel", "bird", "choir", "station")
    for _, slug, _ in pr.WINNERS:
        assert not any(b in slug for b in banned), slug


def test_all_raw_files_exist():
    for raw_name, _, _ in pr.WINNERS:
        assert os.path.exists(os.path.join(pr.RAW, raw_name)), raw_name
    for files in pr.CONCEPTS.values():
        for fn in files:
            assert os.path.exists(os.path.join(pr.RAW, fn)), fn


def test_concepts_six_with_five_candidates_each():
    assert len(pr.CONCEPTS) == 6
    for files in pr.CONCEPTS.values():
        assert len(files) == 5


def test_brighten_and_brightness_helpers():
    from PIL import Image
    im = Image.new("RGB", (10, 10), (100, 100, 100))
    assert abs(pr.mean_brightness(im) - 100) < 1
    br = pr.brighten(im)
    assert br.getpixel((0, 0)) == (125, 125, 125)
