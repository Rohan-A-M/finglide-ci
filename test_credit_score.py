import unittest
from credit_score import process_score

class TestCreditScore(unittest.TestCase):
    def test_approval(self):
        self.assertEqual(process_score(750), "Approved")

    def test_rejection(self):
        self.assertEqual(process_score(600), "Rejected")

if __name__ == '__main__':
    unittest.main()
