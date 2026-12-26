"""Description preservation + fresh-skeleton tests for build_pin_queue.

Regression context (2026-12-25): the 120 pending pin descriptions were
rewritten by hand, per image, to the Banula three-part formula. A queue
rebuild used to regenerate every description from the PACKS keyword
template, silently wiping that work. These tests pin the two guarantees:

1. A rebuild preserves the on-disk description of any item that already
   exists in the pending/batch queues (matched by pack + image).
2. A genuinely new item gets the three-part skeleton whose scene slot is
   an explicit TODO marker, and the item is reported as needing a
   handwritten scene sentence — a template sentence never poses as a
   per-image description.
"""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build_pin_queue as q

URLS = {
    cfg["listing_id"]: f"https://www.etsy.com/listing/{cfg['listing_id']}/slug"
    for cfg in q.PACKS.values()
}

HANDWRITTEN = (
    "A snow-covered peak catches the first pink light of sunrise above a "
    "valley filled with cloud and dark pine ridges. 🍃 Perfect for a calm "
    "iPhone lock screen and a deep breath every time you unlock 👉 Tap to "
    "explore the full Zen Landscape wallpaper pack on Etsy: "
    "https://www.etsy.com/listing/4646611784/zen-landscape-wallpapers-mountain"
)


def collect_all():
    return q.collect_pack_items(q.DEFAULT_ART_ROOT, URLS)


class PreservationTests(unittest.TestCase):
    def test_rebuild_preserves_existing_description(self):
        items = collect_all()
        target = items[0]
        existing = {q.description_identity(target): HANDWRITTEN}
        preserved = q.apply_preserved_descriptions(items, existing)
        self.assertEqual(preserved, 1)
        self.assertEqual(target["description"], HANDWRITTEN)
        # Untouched items keep their fresh skeleton.
        self.assertIn(q.SCENE_TODO_MARKER, items[1]["description"])

    def test_preservation_matches_by_pack_and_image_not_title(self):
        # Same pack + image identity under a regenerated title/URL still
        # matches; a different image in the same pack does not.
        items = collect_all()
        target = dict(items[0], title="Regenerated Title", link=items[0]["link"])
        existing = {q.description_identity(items[0]): HANDWRITTEN}
        preserved = q.apply_preserved_descriptions([target], existing)
        self.assertEqual(preserved, 1)
        self.assertEqual(target["description"], HANDWRITTEN)
        other = items[1]
        preserved = q.apply_preserved_descriptions([other], existing)
        self.assertEqual(preserved, 0)
        self.assertNotEqual(other["description"], HANDWRITTEN)

    def test_load_existing_descriptions_pending_wins(self):
        with tempfile.TemporaryDirectory() as td:
            base = collect_all()[0]
            batch_item = dict(base, description="batch version")
            pending_item = dict(base, description="pending version")
            with open(os.path.join(td, "pin_queue_batch1.json"), "w") as f:
                json.dump([batch_item], f)
            with open(os.path.join(td, "pin_queue_pending.json"), "w") as f:
                json.dump([pending_item], f)
            existing = q.load_existing_descriptions(td)
            self.assertEqual(
                existing[q.description_identity(base)], "pending version")

    def test_load_existing_descriptions_skips_missing_and_empty(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(q.load_existing_descriptions(td), {})
            item = dict(collect_all()[0], description="  ")
            with open(os.path.join(td, "pin_queue_pending.json"), "w") as f:
                json.dump([item], f)
            self.assertEqual(q.load_existing_descriptions(td), {})


class FreshSkeletonTests(unittest.TestCase):
    def test_new_item_uses_three_part_skeleton_and_is_flagged(self):
        items = collect_all()
        fresh = items[0]
        desc = fresh["description"]
        # Part 1: scene slot is the explicit TODO marker, at the front.
        self.assertTrue(desc.startswith(q.SCENE_TODO_MARKER))
        # Part 2: a use sentence with the iPhone lock screen slot.
        self.assertIn("iPhone lock screen", desc)
        self.assertIn("🍃", desc)
        # Part 3: full-pack CTA carrying the item's own real listing URL,
        # followed by the hashtag tail (third form, 2026-12-26).
        self.assertIn("👉 Tap to explore the full", desc)
        self.assertIn(fresh["link"], desc)
        self.assertGreaterEqual(q.description_hashtag_count(desc), 4)
        self.assertIn(q.CTA_PACK_NAMES[fresh["source_pack"]], desc)
        # Flagged as needing a handwritten scene sentence.
        self.assertEqual(q.needs_handwritten_scene([fresh]),
                         [fresh["listing_key"]])

    def test_preserved_item_is_not_flagged(self):
        items = collect_all()
        target = items[0]
        q.apply_preserved_descriptions(
            items, {q.description_identity(target): HANDWRITTEN})
        self.assertEqual(q.needs_handwritten_scene([target]), [])

    def test_all_fresh_skeletons_fit_length_and_carry_marker(self):
        for item in collect_all():
            self.assertLessEqual(len(item["description"]), 500)
            self.assertIn(q.SCENE_TODO_MARKER, item["description"])
            self.assertIn(item["link"], item["description"])
            self.assertGreaterEqual(
                q.description_hashtag_count(item["description"]), 4)

    def test_use_sentence_variants_rotate(self):
        cfg = q.PACKS["L25"]
        descs = {q.build_fresh_description("L25", cfg, idx, URLS[cfg["listing_id"]])
                 for idx in (1, 2, 3)}
        self.assertEqual(len(descs), len(q.USE_SENTENCE_VARIANTS))


if __name__ == "__main__":
    unittest.main()
