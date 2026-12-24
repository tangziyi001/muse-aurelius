import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build_pin_queue as q


class BuildPinQueueTests(unittest.TestCase):
    def test_extract_listing_urls_uses_latest_snapshot(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "etsy_2026-01-01.jsonl")
            records = [
                {"type": "snapshot", "listings": [
                    {"listing_id": 4646256549,
                     "url": "https://www.etsy.com/listing/4646256549/old"}]},
                {"type": "snapshot", "listings": [
                    {"listing_id": 4646256549,
                     "url": "https://www.etsy.com/listing/4646256549/new"}]},
            ]
            with open(path, "w") as f:
                for record in records:
                    f.write(json.dumps(record) + "\n")
            urls = q.extract_listing_urls(td, [4646256549])
            self.assertTrue(urls[4646256549].endswith("/new"))

    def test_validate_queue_rejects_duplicate_and_mismatched_url(self):
        item = {
            "listing_key": "L23-01",
            "listing_id": 4646256549,
            "image_path": "/tmp/example.jpg",
            "title": "Example",
            "description": "Description",
            "link": "https://www.etsy.com/listing/4646256549/example",
            "alt_text": "Example",
        }
        self.assertTrue(q.validate_queue([item], require_files=False))
        with self.assertRaises(ValueError):
            q.validate_queue([item, item], require_files=False)
        bad = dict(item, link="https://www.etsy.com/listing/123/example")
        with self.assertRaises(ValueError):
            q.validate_queue([bad], require_files=False)

    def test_packs_cover_all_live_listings(self):
        # Regression (2026-12-24): wave reports claimed the pin queue grew
        # 40->70 while PACKS still held only L23-L25, so rebuilds silently
        # produced a 30-item queue missing every pack listed after L25.
        expected = {"L23", "L24", "L25", "L27", "L28", "L29", "L30", "L31"}
        self.assertEqual(set(q.PACKS), expected)
        ids = [cfg["listing_id"] for cfg in q.PACKS.values()]
        self.assertEqual(len(ids), len(set(ids)))
        for key, cfg in q.PACKS.items():
            self.assertEqual(len(cfg["designs"]), 10, key)
        urls = {cfg["listing_id"]:
                f"https://www.etsy.com/listing/{cfg['listing_id']}/x"
                for cfg in q.PACKS.values()}
        items = q.collect_pack_items("/nonexistent", urls)
        self.assertEqual(len(items), 80)
        per_pack = {}
        for item in items:
            per_pack[item["source_pack"]] = per_pack.get(item["source_pack"], 0) + 1
            self.assertIn(f"/listing/{item['listing_id']}/", item["link"])
        self.assertEqual(per_pack, {key: 10 for key in expected})

    def test_humanize_image_name(self):
        self.assertEqual(
            q.humanize_image_name("champions_r3_landscape_lone-peak-sunrise.jpg"),
            "Landscape Lone Peak Sunrise",
        )


if __name__ == "__main__":
    unittest.main()
