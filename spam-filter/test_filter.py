import unittest
from filter_sms import predict


class MessageTests(unittest.TestCase):
    def test_spam(self):
        self.assertEqual(predict("FREE cash reward!")[0], "Spam")

    def test_personal(self):
        self.assertEqual(predict("Lunch at noon?")[0], "Personal")

    def test_unseen(self):
        self.assertEqual(predict("Meteor shower tonight"), ("Unknown", []))
