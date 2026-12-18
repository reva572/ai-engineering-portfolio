import unittest
from evaluate import evaluate


class RankingTests(unittest.TestCase):
    def test_cutoff_excludes_late_hits(self):
        cases = [{"relevant": ["b"], "ranked": ["a", "b"]}]
        self.assertEqual(evaluate(cases, 1)["hit_rate"], 0)
        self.assertEqual(evaluate(cases, 2)["mean_reciprocal_rank"], 0.5)

    def test_empty_ranking_counts_as_miss(self):
        self.assertEqual(evaluate([{"relevant": ["x"], "ranked": []}], 3)["hit_rate"], 0)
