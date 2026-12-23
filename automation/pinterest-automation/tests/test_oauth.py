import base64
import json
import os
import sys
import unittest
import urllib.parse
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import oauth


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return json.dumps(self.payload).encode()


class OAuthTests(unittest.TestCase):
    def test_build_auth_url_uses_required_scopes(self):
        url = oauth.build_auth_url("123", "https://example.test/callback")
        parsed = urllib.parse.urlparse(url)
        params = urllib.parse.parse_qs(parsed.query)
        self.assertEqual(params["client_id"], ["123"])
        self.assertEqual(params["response_type"], ["code"])
        self.assertEqual(
            params["scope"],
            ["boards:read,boards:write,pins:read,pins:write"],
        )

    def test_exchange_code_posts_basic_auth_and_form_fields(self):
        captured = {}

        def fake_urlopen(req, timeout=0):
            captured["authorization"] = req.headers["Authorization"]
            captured["body"] = urllib.parse.parse_qs(req.data.decode())
            return FakeResponse({"access_token": "dummy", "refresh_token": "rotated"})

        with mock.patch.object(oauth.urllib.request, "urlopen", fake_urlopen):
            result = oauth.exchange_code(
                "123", "dummy-secret", "one-time-code", "https://example.test/callback")

        expected = "Basic " + base64.b64encode(b"123:dummy-secret").decode()
        self.assertEqual(captured["authorization"], expected)
        self.assertEqual(captured["body"]["grant_type"], ["authorization_code"])
        self.assertEqual(captured["body"]["code"], ["one-time-code"])
        self.assertEqual(result["refresh_token"], "rotated")


if __name__ == "__main__":
    unittest.main()
