import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import post_pins


class PostPinsTests(unittest.TestCase):
    def test_dry_run_validates_queue_without_tokens(self):
        with tempfile.TemporaryDirectory() as td:
            image = os.path.join(td, "pin.jpg")
            with open(image, "wb") as f:
                f.write(b"fake")
            item = {
                "listing_key": "L23-01",
                "listing_id": 4646256549,
                "image_path": image,
                "title": "Example",
                "description": "Description",
                "link": "https://www.etsy.com/listing/4646256549/example",
                "alt_text": "Example",
                "asset_status": "in_listing",
            }
            queue = os.path.join(td, "queue.json")
            with open(queue, "w") as f:
                json.dump([item], f)
            with mock.patch.object(post_pins, "POSTED_FILE", os.path.join(td, "posted.json")), \
                 mock.patch.object(post_pins, "LOG_FILE", os.path.join(td, "log.txt")):
                self.assertEqual(post_pins.main(["--dry-run", "--queue", queue]), 0)
                with open(os.path.join(td, "log.txt")) as f:
                    log = f.read()
            self.assertIn("DRY-RUN would post L23-01", log)

    def test_load_queue_rejects_champion_hold_items(self):
        with tempfile.TemporaryDirectory() as td:
            image = os.path.join(td, "pin.jpg")
            with open(image, "wb") as f:
                f.write(b"fake")
            item = {
                "listing_key": "CHAMP-1",
                "listing_id": 4646256549,
                "image_path": image,
                "title": "Example",
                "description": "Description",
                "link": "https://www.etsy.com/listing/4646256549/example",
                "asset_status": "champion_pool_unlisted",
            }
            queue = os.path.join(td, "queue.json")
            with open(queue, "w") as f:
                json.dump([item], f)
            with self.assertRaises(ValueError):
                post_pins.load_queue(queue)


if __name__ == "__main__":
    unittest.main()
