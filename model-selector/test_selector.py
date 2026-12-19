import unittest
from select_model import choose


class SelectionTests(unittest.TestCase):
    def setUp(self):
        self.rows = [dict(model=name, accuracy_pct=acc, p95_ms=ms, usd_per_1000_requests=cost)
                     for name, acc, ms, cost in [("A", 90, 500, "2"), ("B", 95, 400, "10")]]

    def test_inclusive_limits_and_numeric_cost(self):
        self.assertEqual(choose(self.rows, 90, 500)[-1], "A")

    def test_higher_accuracy_requirement(self):
        self.assertEqual(choose(self.rows, 95, 500)[-1], "B")

    def test_no_eligible_model(self):
        self.assertIsNone(choose(self.rows, 95, 300))
