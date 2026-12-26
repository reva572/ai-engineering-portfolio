import unittest
from timing import measure


class TimingTests(unittest.TestCase):
    def test_ignore_blank_events(self):
        self.assertEqual(measure([dict(ms=i, text=t) for i, t in
                                  [(0, ""), (1, "OK"), (2, " ")]]), (1, 1))

    def test_zero_offset_is_valid(self):
        self.assertEqual(measure([dict(ms=0, text="a"), dict(ms=8, text="b")]), (0, 8))

    def test_invalid_traces(self):
        for trace in [[], [dict(ms=3, text=" ")], [dict(ms=4, text="a"), dict(ms=2, text="b")]]:
            with self.subTest(trace=trace), self.assertRaises(ValueError):
                measure(trace)
