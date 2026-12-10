import unittest
from src.sequences import factorial, fibonacci


class TestSequences(unittest.TestCase):
    def test_fibonacci(self):
        self.assertEqual([fibonacci(i) for i in range(7)], [0, 1, 1, 2, 3, 5, 8])

    def test_factorial(self):
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(5), 120)

    def test_negative_raises(self):
        with self.assertRaises(ValueError):
            fibonacci(-1)
        with self.assertRaises(ValueError):
            factorial(-2)


if __name__ == "__main__":
    unittest.main()
