import unittest
from collections import Counter
from monitor import compare


class MixTests(unittest.TestCase):
    def test_growth_with_same_proportions(self):
        _, distance = compare(Counter(a=2, b=1), Counter(a=20, b=10))
        self.assertEqual(distance, 0)

    def test_complete_replacement(self):
        changes, distance = compare(Counter(old=4), Counter(new=7))
        self.assertEqual(distance, 1)
        self.assertEqual(changes, {"old": -1, "new": 1})
