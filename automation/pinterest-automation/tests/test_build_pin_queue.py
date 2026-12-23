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

    def test_humanize_image_name(self):
        self.assertEqual(
            q.humanize_image_name("champions_r3_landscape_lone-peak-sunrise.jpg"),
            "Landscape Lone Peak Sunrise",
        )


if __name__ == "__main__":
    unittest.main()
