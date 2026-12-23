import unittest
from audit import align


class TranscriptTests(unittest.TestCase):
    def test_operations(self):
        for transcript, edit in [
            ("send two boxes", ("replace", "three", "two")),
            ("send boxes", ("delete", "three", "")),
            ("please send three boxes", ("insert", "", "please")),
        ]:
            with self.subTest(transcript=transcript):
                self.assertEqual(align("send three boxes", transcript), ([edit], 3))

    def test_normalization(self):
        self.assertEqual(align("Send   BOXES", "send boxes"), ([], 2))

    def test_empty_transcripts(self):
        self.assertEqual(align("yes", ""), ([("delete", "yes", "")], 1))
        with self.assertRaises(ValueError):
            align("", "yes")
