import unittest
from src.string_analysis import is_palindrome, word_count


class TestStringAnalysis(unittest.TestCase):
    def test_is_palindrome(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(is_palindrome("github"))

    def test_word_count(self):
        self.assertEqual(word_count("one two   three"), 3)
        self.assertEqual(word_count("   "), 0)


if __name__ == "__main__":
    unittest.main()
