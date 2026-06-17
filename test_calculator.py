import unittest

from calculator import add, subtract, multiply, divide, power


class TestAdd(unittest.TestCase):
    def test_adds_two_positive_numbers(self):
        # given two positive integers
        # when added
        # then their sum is returned
        self.assertEqual(add(2, 3), 5)

    def test_adds_negative_and_positive(self):
        # given a negative and a positive integer
        # when added
        # then the signed sum is returned
        self.assertEqual(add(-1, 1), 0)

    def test_adds_zero(self):
        # given zero and a positive integer
        # when added
        # then the original integer is returned
        self.assertEqual(add(0, 7), 7)


class TestSubtract(unittest.TestCase):
    def test_subtracts_smaller_from_larger(self):
        # given two integers
        # when the second is subtracted from the first
        # then the difference is returned
        self.assertEqual(subtract(5, 3), 2)

    def test_subtract_resulting_in_negative(self):
        # given a smaller minuend than subtrahend
        # when subtracted
        # then a negative difference is returned
        self.assertEqual(subtract(1, 4), -3)

    def test_subtract_zero(self):
        # given a number and zero
        # when subtracted
        # then the original number is returned
        self.assertEqual(subtract(7, 0), 7)


class TestMultiply(unittest.TestCase):
    def test_multiplies_two_positive_numbers(self):
        # given two positive integers
        # when multiplied
        # then their product is returned
        self.assertEqual(multiply(3, 4), 12)

    def test_multiplies_by_zero(self):
        # given a positive integer and zero
        # when multiplied
        # then zero is returned
        self.assertEqual(multiply(9, 0), 0)

    def test_multiplies_negative_numbers(self):
        # given two negative integers
        # when multiplied
        # then a positive product is returned
        self.assertEqual(multiply(-2, -5), 10)


class TestDivide(unittest.TestCase):
    def test_divides_evenly(self):
        # given two positive integers that divide evenly
        # when divided
        # then the quotient is returned
        self.assertEqual(divide(10, 2), 5)

    def test_divides_to_float(self):
        # given two integers that do not divide evenly
        # when divided
        # then a float quotient is returned
        self.assertEqual(divide(7, 2), 3.5)

    def test_divides_negative(self):
        # given a negative dividend and positive divisor
        # when divided
        # then a negative quotient is returned
        self.assertEqual(divide(-9, 3), -3)

    def test_divides_by_zero_raises(self):
        # given a positive dividend and zero divisor
        # when divided
        # then a ValueError is raised
        with self.assertRaises(ValueError):
            divide(5, 0)


class TestPower(unittest.TestCase):
    def test_power_positive(self):
        # given a positive base and exponent
        # when raised to the power
        # then the result is returned
        self.assertEqual(power(2, 3), 8)

    def test_power_zero_exponent(self):
        # given a non-zero base and zero exponent
        # when raised to the power
        # then one is returned
        self.assertEqual(power(5, 0), 1)

    def test_power_negative_exponent(self):
        # given a positive base and negative exponent
        # when raised to the power
        # then a fraction is returned
        self.assertEqual(power(2, -1), 0.5)


if __name__ == "__main__":
    unittest.main()
