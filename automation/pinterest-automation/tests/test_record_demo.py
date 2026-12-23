import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "upgrade-kit"))
import record_demo


class RecordDemoTests(unittest.TestCase):
    def test_refuses_without_explicit_trial_confirmation(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(record_demo.main(), 2)


if __name__ == "__main__":
    unittest.main()
