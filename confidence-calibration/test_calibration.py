import unittest
from calibration import summarize


class CalibrationTests(unittest.TestCase):
    def test_endpoints_and_quarter_boundary(self):
        rows = [dict(probability=p, outcome=y) for p, y in [(0, 0), (.25, 1), (1, 1)]]
        score, groups = summarize(rows)
        self.assertAlmostEqual(score, .75**2 / 3)
        self.assertEqual([len(group) for group in groups], [1, 1, 0, 1])

    def test_invalid_and_empty_input(self):
        for rows in ([], [dict(probability="nan", outcome="0")], [dict(probability=".5", outcome="2")]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                summarize(rows)
