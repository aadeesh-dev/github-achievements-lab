import unittest
from src.math_basic import clamp, sign


class TestMathBasic(unittest.TestCase):
    def test_clamp_within_bounds(self):
        self.assertEqual(clamp(5, 0, 10), 5)

    def test_clamp_edges(self):
        self.assertEqual(clamp(-3, 0, 10), 0)
        self.assertEqual(clamp(15, 0, 10), 10)

    def test_clamp_invalid_bounds(self):
        with self.assertRaises(ValueError):
            clamp(5, 10, 0)

    def test_sign(self):
        self.assertEqual(sign(42), 1)
        self.assertEqual(sign(-7), -1)
        self.assertEqual(sign(0), 0)


if __name__ == "__main__":
    unittest.main()
