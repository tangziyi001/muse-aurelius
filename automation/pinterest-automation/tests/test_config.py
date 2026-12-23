import os
import stat
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config


class ConfigTests(unittest.TestCase):
    def test_env_and_tokens_are_private_and_round_trip(self):
        with tempfile.TemporaryDirectory() as td:
            env_file = os.path.join(td, "env")
            tokens_file = os.path.join(td, "tokens.json")
            with mock.patch.object(config, "CONFIG_DIR", td), \
                 mock.patch.object(config, "ENV_FILE", env_file), \
                 mock.patch.object(config, "TOKENS_FILE", tokens_file):
                config.save_env({"PINTEREST_APP_ID": "123", "PINTEREST_APP_SECRET": "dummy"})
                self.assertEqual(config.load_env()["PINTEREST_APP_ID"], "123")
                self.assertEqual(stat.S_IMODE(os.stat(env_file).st_mode), 0o600)

                config.save_tokens({"access_token": "dummy", "refresh_token": "dummy2"})
                self.assertEqual(config.load_tokens()["refresh_token"], "dummy2")
                self.assertEqual(stat.S_IMODE(os.stat(tokens_file).st_mode), 0o600)

    def test_missing_tokens_returns_none(self):
        with tempfile.TemporaryDirectory() as td:
            missing = os.path.join(td, "tokens.json")
            with mock.patch.object(config, "TOKENS_FILE", missing):
                self.assertIsNone(config.load_tokens())


if __name__ == "__main__":
    unittest.main()
