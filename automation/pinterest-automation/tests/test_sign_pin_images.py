import json
import os
import sys
import tempfile
import unittest
import unittest.mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sign_pin_images as sp


class TestSignPinImages(unittest.TestCase):
    def test_signed_path_mapping_is_pure(self):
        p = sp.pin_signed_path("/some/pack/zen_L31_phone_1170x2532_01.jpg")
        self.assertEqual(os.path.dirname(p), sp.SIGNED_DIR)
        self.assertEqual(os.path.basename(p),
                         "zen_L31_phone_1170x2532_01.jpg")

    def test_ensure_missing_raw_returns_none(self):
        self.assertIsNone(sp.ensure_pin_signed("/nonexistent/x.jpg"))

    def test_ensure_signs_native_size_corner_only(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as td:
            raw = os.path.join(td, "raw.jpg")
            Image.new("RGB", (300, 600), (14, 14, 14)).save(raw)
            signed_dir = os.path.join(td, "signed")
            with unittest.mock.patch.object(sp, "SIGNED_DIR", signed_dir):
                out = sp.ensure_pin_signed(raw)
                self.assertTrue(os.path.isfile(out))
                im = Image.open(out)
                self.assertEqual(im.size, (300, 600))  # native, no rescale
                self.assertEqual(im.getpixel((4, 4)), (14, 14, 14))
                corner = im.crop((230, 530, 300, 600))
                self.assertGreater(
                    corner.getchannel("R").getextrema()[1], 100)
                # cached second call: same path, no rewrite
                mtime = os.path.getmtime(out)
                self.assertEqual(sp.ensure_pin_signed(raw), out)
                self.assertEqual(os.path.getmtime(out), mtime)

    def test_rewrite_queue_file_points_items_at_signed(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as td:
            raw = os.path.join(td, "raw.jpg")
            Image.new("RGB", (120, 240), (20, 20, 20)).save(raw)
            qpath = os.path.join(td, "q.json")
            with open(qpath, "w") as f:
                json.dump([{"listing_key": "L99-01", "image_path": raw}], f)
            with unittest.mock.patch.object(
                    sp, "SIGNED_DIR", os.path.join(td, "signed")):
                self.assertEqual(sp.rewrite_queue_file(qpath), 1)
                items = json.load(open(qpath))
                self.assertEqual(os.path.dirname(items[0]["image_path"]),
                                 os.path.join(td, "signed"))
                # idempotent
                self.assertEqual(sp.rewrite_queue_file(qpath), 0)


if __name__ == "__main__":
    unittest.main()
