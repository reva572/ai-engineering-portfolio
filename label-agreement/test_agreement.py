import unittest
from agreement import summarize


class AgreementTests(unittest.TestCase):
    def test_opposite_labels(self):
        rows = [dict(id="1", a="x", b="y"), dict(id="2", a="y", b="x")]
        self.assertEqual(summarize(rows), (0, 2, -1, [("1", "x", "y"), ("2", "y", "x")]))

    def test_single_shared_category(self):
        self.assertIsNone(summarize([dict(id="1", a="x", b="x")])[2])

    def test_duplicate_item(self):
        with self.assertRaises(ValueError):
            summarize([dict(id="1", a="x", b="y")] * 2)
