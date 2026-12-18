import unittest
from forecast import benchmark


class ForecastTests(unittest.TestCase):
    def test_weekly_pattern(self):
        self.assertEqual(benchmark([5, 5, 5, 5, 5, 9, 9, 5]),
                         {"Yesterday": 4, "Same weekday last week": 0})

    def test_both_methods_use_same_evaluation_days(self):
        self.assertEqual(benchmark([10] * 7 + [14, 12]),
                         {"Yesterday": 3, "Same weekday last week": 3})
