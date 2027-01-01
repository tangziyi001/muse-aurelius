"""Unit tests for the Save call-to-action landing (2027-01-01).

Covers build_pin_queue.insert_save_cta (position, idempotency, loud
failures), the four-part fresh-description skeleton, and the
apply_save_cta migration (pending no-op, batch1 sync, posted packs
untouched, backups written).
"""
import json
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import apply_save_cta
import build_pin_queue as q

NO_SAVE = (
    "A quiet bamboo grove with real water over stone. 🍃 Perfect for a "
    "serene iPhone lock screen 👉 Tap to explore the full Bamboo Grove "
    "wallpaper pack on Etsy: https://www.etsy.com/listing/4647775922/x "
    "#bamboo #phonewallpaper #lockscreen #naturewallpaper"
)
WITH_SAVE = (
    "A quiet bamboo grove with real water over stone. 🍃 Perfect for a "
    "serene iPhone lock screen Save this pin for later! 👉 Tap to "
    "explore the full Bamboo Grove wallpaper pack on Etsy: "
    "https://www.etsy.com/listing/4647775922/x "
    "#bamboo #phonewallpaper #lockscreen #naturewallpaper"
)


class InsertSaveCtaTest(unittest.TestCase):
    def test_inserts_immediately_before_cta(self):
        self.assertEqual(q.insert_save_cta(NO_SAVE), WITH_SAVE)

    def test_idempotent(self):
        self.assertEqual(q.insert_save_cta(WITH_SAVE), WITH_SAVE)
        once = q.insert_save_cta(NO_SAVE)
        self.assertEqual(q.insert_save_cta(once), once)

    def test_missing_cta_raises(self):
        with self.assertRaises(ValueError):
            q.insert_save_cta("A scene sentence with no CTA at all.")

    def test_over_500_chars_raises(self):
        long_desc = ("x" * 440) + " 👉 Tap to explore the full Pack on Etsy: u"
        self.assertLessEqual(len(long_desc), 500)
        with self.assertRaises(ValueError):
            q.insert_save_cta(long_desc)


class FreshDescriptionTest(unittest.TestCase):
    def test_skeleton_is_four_part(self):
        cfg = q.PACKS["L34"]
        desc = q.build_fresh_description(
            "L34", cfg, 1, "https://www.etsy.com/listing/4647775922/x")
        self.assertIn(q.SAVE_CTA_SENTENCE, desc)
        # Order: Save call before the full-pack CTA, hashtags last.
        self.assertLess(desc.index(q.SAVE_CTA_SENTENCE),
                        desc.index("👉 Tap to explore the full"))
        self.assertGreaterEqual(q.description_hashtag_count(desc), 4)
        self.assertLessEqual(len(desc), 500)


def _item(key, pack, desc, img):
    return {
        "listing_key": key, "listing_id": 4647775922,
        "image_path": img, "title": "T", "description": desc,
        "link": "https://www.etsy.com/listing/4647775922/x",
        "alt_text": "a", "board": "B", "source_pack": pack,
    }


class MigrateTest(unittest.TestCase):
    def test_migration_syncs_batch_pending_subset_only(self):
        tmp = tempfile.mkdtemp()
        try:
            promo = os.path.join(tmp, "promo")
            os.makedirs(promo)
            img = "/img/bamboo_L34_phone-lockscreen_1170x2532_01.jpg"
            pending = [_item("L34-01", "L34", WITH_SAVE, img)]
            batch = [
                _item("L34-01", "L34", NO_SAVE, img),          # pending: fix
                _item("L23-01", "L23", NO_SAVE, "/img/other.jpg"),  # posted
            ]
            for name, data in (("pin_queue_pending.json", pending),
                               ("pin_queue_batch1.json", batch)):
                with open(os.path.join(promo, name), "w",
                          encoding="utf-8") as f:
                    json.dump(data, f)
            backup_dir = os.path.join(tmp, "backup")
            result = apply_save_cta.migrate(promo, backup_dir)

            self.assertEqual(result["pending_changed"], 0)
            self.assertEqual(result["batch_pending_subset_changed"], 1)
            with open(os.path.join(promo, "pin_queue_batch1.json"),
                      encoding="utf-8") as f:
                after = {i["listing_key"]: i["description"]
                         for i in json.load(f)}
            self.assertEqual(after["L34-01"], WITH_SAVE)
            self.assertEqual(after["L23-01"], NO_SAVE)  # posted: untouched
            self.assertTrue(os.path.isfile(
                os.path.join(backup_dir, "pin_queue_batch1.json")))
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
