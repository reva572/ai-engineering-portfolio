import unittest
from replay import replay


class CacheTests(unittest.TestCase):
    def test_hit_refreshes_recency(self):
        self.assertEqual(replay(["a", "b", "a", "c", "a", "b"], 2), (2, 4))

    def test_disabled_cache(self):
        self.assertEqual(replay(["a", "a"], 0), (0, 2))

    def test_empty_and_invalid_traces(self):
        self.assertEqual(replay([], 3), (0, 0))
        with self.assertRaises(ValueError):
            replay([""], 3)
