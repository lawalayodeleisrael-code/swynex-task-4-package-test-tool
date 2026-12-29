import unittest
from invoice_tool import process

class TestInvoiceTool(unittest.TestCase):
    def test_empty_records(self):
        valid, empty, dup = process('practice-data.csv', 'test_output.csv')
        self.assertTrue(len(empty) >= 2, "Should detect empty records")

    def test_duplicate_records(self):
        valid, empty, dup = process('practice-data.csv', 'test_output.csv')
        self.assertEqual(len(dup), 1, "Should detect 1 duplicate INV-002")

    def test_valid_records(self):
        valid, empty, dup = process('practice-data.csv', 'test_output.csv')
        self.assertEqual(len(valid), 4, "Should keep 4 valid records")

if __name__ == "__main__":
    unittest.main()