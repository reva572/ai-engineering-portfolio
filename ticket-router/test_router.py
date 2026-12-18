import unittest
from router import route


class RoutingTests(unittest.TestCase):
    def test_routes_examples(self):
        for text, expected in [
            ("I was charged twice", "Billing"),
            ("Please reset my password", "Accounts"),
            ("Track my parcel", "Shipping"),
            ("Do you sell umbrellas?", "Human review"),
            ("download invoice reset password", "Human review"),
            ("", "Human review"),
        ]:
            with self.subTest(text=text):
                self.assertEqual(route(text)[0], expected)
