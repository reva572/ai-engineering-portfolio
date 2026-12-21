import unittest
from budget import assess


class BudgetTests(unittest.TestCase):
    def test_skips_oversized_chunk_and_handles_exact_fit(self):
        case = dict(required=["b"], ranked_chunks=[["a", 20], ["b", 8]])
        self.assertEqual(assess(case, 8), (8, ["b"], set()))

    def test_reports_unretrieved_evidence(self):
        case = dict(required=["missing"], ranked_chunks=[])
        self.assertEqual(assess(case, 8), (0, [], {"missing"}))
