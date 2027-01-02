import unittest
from unittest.mock import patch
from context import cache


class CacheTests(unittest.TestCase):
    def test_no_authority(self):
        data, state = cache.lookup({"a": {"type": "APPROVAL", "evidence": "sensitive"}}, cold=True)
        self.assertEqual(state, "COLD")
        self.assertNotIn("sensitive", str(data))

    def test_cache_failure(self):
        with patch.object(cache, "location", side_effect=OSError("offline")):
            self.assertEqual(cache.lookup({})[1], "INVALID")

    def test_bad_schema(self):
        with self.assertRaises(ValueError):
            cache.validate({"grants": True})
