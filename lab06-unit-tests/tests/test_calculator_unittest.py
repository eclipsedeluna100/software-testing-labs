import unittest

from calculator import Calculator


class TestCalculatorUnittest(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_add(self):
        self.assertEqual(self.calc.add(2, 3), 5)

    def test_divide(self):
        self.assertEqual(self.calc.divide(10, 2), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            self.calc.divide(1, 0)

    def test_is_prime(self):
        self.assertTrue(self.calc.is_prime_number(17))
        self.assertFalse(self.calc.is_prime_number(4))


if __name__ == "__main__":
    unittest.main()
