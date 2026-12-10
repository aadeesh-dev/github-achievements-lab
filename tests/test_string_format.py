import unittest
from src.string_format import slugify, truncate


class TestStringFormat(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify("Hello, World! 2026"), "hello-world-2026")
        self.assertEqual(slugify("  Multiple   Spaces  "), "multiple-spaces")

    def test_truncate(self):
        self.assertEqual(truncate("short", 10), "short")
        self.assertEqual(truncate("hello world", 8), "hello...")
        self.assertEqual(truncate("hello", 2), "..")


if __name__ == "__main__":
    unittest.main()
