import unittest
from batching import padding


class PaddingTests(unittest.TestCase):
    def test_partial_batch(self):
        self.assertEqual(padding([2, 8, 9], 2), 6)

    def test_single_item_batches(self):
        self.assertEqual(padding([3, 9], 1), 0)

    def test_invalid_inputs(self):
        for lengths, size in [([], 1), ([3], 0), ([False], 1), ([-1], 1)]:
            with self.subTest(lengths=lengths, size=size), self.assertRaises(ValueError):
                padding(lengths, size)
