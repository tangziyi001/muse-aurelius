import base64
import os
import sys
import tempfile
import time
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import client as client_module


class PinterestClientTests(unittest.TestCase):
    def make_client(self, tokens):
        with mock.patch.object(client_module.config, "load_env",
                               return_value={"PINTEREST_APP_ID": "123",
                                             "PINTEREST_APP_SECRET": "dummy"}), \
             mock.patch.object(client_module.config, "load_tokens", return_value=tokens):
            return client_module.PinterestClient()

    def test_refresh_persists_rotated_tokens_wholesale(self):
        old = {"access_token": "old", "refresh_token": "old-refresh", "expires_at": 0}
        c = self.make_client(old)
        new = {"access_token": "new", "refresh_token": "new-refresh", "expires_in": 100}
        saved = []
        with mock.patch.object(client_module.oauth, "refresh_tokens", return_value=new.copy()), \
             mock.patch.object(client_module.config, "save_tokens", side_effect=saved.append):
            self.assertEqual(c._ensure_access_token(), "new")
        self.assertEqual(saved[0]["refresh_token"], "new-refresh")
        self.assertGreater(saved[0]["expires_at"], time.time())

    def test_create_pin_builds_base64_media_source_and_truncates(self):
        c = self.make_client({"access_token": "x", "expires_at": time.time() + 1000})
        captured = {}

        def fake_request(method, path, body=None):
            captured.update(method=method, path=path, body=body)
            return {"id": "pin-1"}

        with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as f:
            f.write(b"fake-jpeg-bytes")
            path = f.name
        try:
            with mock.patch.object(c, "_request", fake_request):
                result = c.create_pin("board-1", path, "t" * 120, "d" * 600,
                                      "https://www.etsy.com/listing/1/example")
        finally:
            os.unlink(path)

        self.assertEqual(result["id"], "pin-1")
        self.assertEqual(captured["method"], "POST")
        self.assertEqual(captured["path"], "/pins")
        self.assertEqual(len(captured["body"]["title"]), 100)
        self.assertEqual(len(captured["body"]["description"]), 500)
        media = captured["body"]["media_source"]
        self.assertEqual(media["source_type"], "image_base64")
        self.assertEqual(base64.b64decode(media["data"]), b"fake-jpeg-bytes")


if __name__ == "__main__":
    unittest.main()
