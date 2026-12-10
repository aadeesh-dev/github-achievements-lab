import unittest
from src.number_theory import gcd, is_prime, lcm


class TestNumberTheory(unittest.TestCase):
    def test_is_prime(self):
        self.assertFalse(is_prime(1))
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(29))
        self.assertFalse(is_prime(35))

    def test_gcd_and_lcm(self):
        self.assertEqual(gcd(54, 24), 6)
        self.assertEqual(lcm(12, 18), 36)
        self.assertEqual(lcm(0, 15), 0)


if __name__ == "__main__":
    unittest.main()
