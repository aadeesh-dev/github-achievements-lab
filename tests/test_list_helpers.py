import unittest
from src.list_helpers import chunk_list, unique_ordered


class TestListHelpers(unittest.TestCase):
    def test_chunk_list(self):
        self.assertEqual(chunk_list([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_chunk_list_invalid_size(self):
        with self.assertRaises(ValueError):
            chunk_list([1, 2], 0)

    def test_unique_ordered(self):
        self.assertEqual(unique_ordered([3, 1, 2, 1, 3, 4]), [3, 1, 2, 4])


if __name__ == "__main__":
    unittest.main()
