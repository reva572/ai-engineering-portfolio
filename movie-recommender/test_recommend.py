import unittest
from recommend import recommend


class RecommendationTests(unittest.TestCase):
    def test_top_match_and_explanation(self):
        self.assertEqual(recommend("Moon Signal")[0], ("Silent Orbit", 2/3, ["mystery", "space"]))

    def test_excludes_favorite(self):
        self.assertNotIn("Moon Signal", [title for title, _, _ in recommend("Moon Signal")])

    def test_no_overlap(self):
        self.assertEqual(recommend("Sunday Kitchen"), [])
