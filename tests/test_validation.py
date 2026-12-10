import unittest
from src.validation import is_non_empty, is_valid_port


class TestValidation(unittest.TestCase):
    def test_is_non_empty(self):
        self.assertTrue(is_non_empty("abc"))
        self.assertFalse(is_non_empty("   "))

    def test_is_valid_port(self):
        self.assertTrue(is_valid_port(8080))
        self.assertFalse(is_valid_port(0))
        self.assertFalse(is_valid_port(70000))
        self.assertFalse(is_valid_port(True))


if __name__ == "__main__":
    unittest.main()
