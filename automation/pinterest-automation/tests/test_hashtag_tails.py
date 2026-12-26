"""Hashtag-tail tests (2026-12-26, Pinterest learning third form).

Finished pin descriptions end with 4-8 topic hashtags AFTER the
full-pack CTA. Tails are per-pack (never one global string), carry one
design-specific tag, and appending is idempotent so the one-off
migration can be re-run safely.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build_pin_queue as q
import apply_hashtag_tails as mig

URLS = {
    cfg["listing_id"]: f"https://www.etsy.com/listing/{cfg['listing_id']}/slug"
    for cfg in q.PACKS.values()
}


class TailShapeTests(unittest.TestCase):
    def test_every_pack_tail_has_4_to_8_tags(self):
        for pack in q.PACK_HASHTAGS:
            tail = q.hashtag_tail(pack, "Volcano")
            tags = tail.split()
            self.assertGreaterEqual(len(tags), 4, pack)
            self.assertLessEqual(len(tags), 8, pack)
            self.assertTrue(all(t.startswith("#") for t in tags), pack)

    def test_tails_differ_across_packs(self):
        tails = {q.hashtag_tail(p, "Volcano") for p in q.PACK_HASHTAGS}
        self.assertEqual(len(tails), len(q.PACK_HASHTAGS))

    def test_topic_relevance_spot_checks(self):
        self.assertIn("#mistyforest", q.hashtag_tail("L38"))
        self.assertIn("#sunset", q.hashtag_tail("L32"))
        self.assertIn("#ocean", q.hashtag_tail("L32"))
        self.assertIn("#lavender", q.hashtag_tail("L33"))
        self.assertIn("#lotus", q.hashtag_tail("L37"))
        self.assertIn("#phonewallpaper", q.hashtag_tail("L25"))

    def test_unknown_pack_falls_back_to_generic(self):
        tags = q.hashtag_tail("L99", "Volcano").split()
        self.assertTrue(4 <= len(tags) <= 8)
        self.assertIn("#phonewallpaper", tags)


class DesignHashtagTests(unittest.TestCase):
    def test_two_content_words_joined(self):
        self.assertEqual(q.design_hashtag("Snowy Lake and Pines"),
                         "#snowylake")

    def test_single_word(self):
        self.assertEqual(q.design_hashtag("Volcano"), "#volcano")

    def test_stopword_only_name(self):
        self.assertIsNone(q.design_hashtag("Above the"))
        self.assertIsNone(q.design_hashtag(""))
        self.assertIsNone(q.design_hashtag(None))

    def test_noun_phrase_with_stopword_inside(self):
        self.assertEqual(q.design_hashtag("Deer by Birch Trees"),
                         "#deerbirch")
        self.assertEqual(q.design_hashtag("Drying Sunlight"),
                         "#dryingsunlight")

    def test_phrase_names_get_no_design_tag(self):
        # Regression (2026-12-26 migration): sutra/phrase design names
        # produced junk tags #allreturns / #godrink on first pass.
        for name in ("All Returns To One", "Go Drink Tea",
                     "Seeing One's Nature", "All Things Are Impermanent",
                     "Beyond Words", "No Wisdom No Attainment"):
            self.assertIsNone(q.design_hashtag(name), name)

    def test_design_tag_inserted_and_deduped(self):
        tail = q.hashtag_tail("L30", "Snowy Lake and Pines")
        self.assertIn("#snowylake", tail)
        self.assertEqual(tail.count("#snowylake"), 1)


class AppendTests(unittest.TestCase):
    DESC = ("A lone pine leans over a still lake. 🍃 Perfect for a calm "
            "iPhone lock screen 👉 Tap to explore the full Mist Forest "
            "wallpaper pack on Etsy: https://www.etsy.com/listing/1/x")

    def test_append_puts_tail_after_cta(self):
        out = q.append_hashtag_tail(self.DESC, "L38",
                                    "All Things Are Impermanent")
        self.assertTrue(out.startswith(self.DESC))
        self.assertGreaterEqual(q.description_hashtag_count(out), 4)
        self.assertLessEqual(len(out), 500)

    def test_append_is_idempotent(self):
        once = q.append_hashtag_tail(self.DESC, "L38", "Pine")
        twice = q.append_hashtag_tail(once, "L38", "Pine")
        self.assertEqual(once, twice)

    def test_append_respects_500_limit(self):
        with self.assertRaises(ValueError):
            q.append_hashtag_tail("x" * 480, "L38", "Pine")


class FreshDescriptionTests(unittest.TestCase):
    def test_fresh_skeleton_ends_with_hashtag_tail(self):
        for item in q.collect_pack_items(q.DEFAULT_ART_ROOT, URLS):
            desc = item["description"]
            self.assertIn(item["link"], desc)
            self.assertGreaterEqual(
                q.description_hashtag_count(desc), 4, item["listing_key"])
            self.assertLessEqual(len(desc), 500)


class MigrationTests(unittest.TestCase):
    def test_design_name_from_title(self):
        self.assertEqual(
            mig.design_name_from_title(
                "Snowy Lake and Pines iPhone Wallpaper | Snow Pack"),
            "Snowy Lake and Pines")

    def test_migrate_item_changes_once(self):
        item = {"description": AppendTests.DESC, "source_pack": "L38",
                "title": "Leaning Pine iPhone Wallpaper | Mist Forest"}
        new = mig.migrate_item(item)
        self.assertIsNotNone(new)
        self.assertGreaterEqual(q.description_hashtag_count(new), 4)
        item["description"] = new
        self.assertIsNone(mig.migrate_item(item))


if __name__ == "__main__":
    unittest.main()
