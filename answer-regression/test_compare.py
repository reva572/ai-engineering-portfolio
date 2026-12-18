import unittest
from compare import compare


class ComparisonTests(unittest.TestCase):
    def test_fixed_and_regressed(self):
        rows = [
            dict(question="A?", expected="New York", baseline="", candidate=" NEW  YORK "),
            dict(question="B?", expected="42", baseline="42", candidate="41"),
        ]
        self.assertEqual(compare(rows), [("A?", False, True), ("B?", True, False)])

    def test_empty_dataset(self):
        with self.assertRaises(ValueError):
            compare([])
