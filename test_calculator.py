import unittest

from calculator import add, divide, multiply, subtract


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


class TestMultiply(unittest.TestCase):
    def test_multiplies_two_positive_numbers(self):
        # given two positive integers
        # when multiplied
        # then their product is returned
        self.assertEqual(multiply(3, 4), 12)

    def test_multiply_by_zero(self):
        # given any integer and zero
        # when multiplied
        # then zero is returned
        self.assertEqual(multiply(7, 0), 0)

    def test_multiplies_negative_numbers(self):
        # given two negative integers
        # when multiplied
        # then a positive product is returned
        self.assertEqual(multiply(-2, -5), 10)


class TestDivide(unittest.TestCase):
    def test_divides_evenly(self):
        # given a dividend divisible by the divisor
        # when divided
        # then the quotient is returned
        self.assertEqual(divide(6, 3), 2.0)

    def test_divides_with_negative_numbers(self):
        # given a negative dividend and positive divisor
        # when divided
        # then a negative quotient is returned
        self.assertEqual(divide(-6, 3), -2.0)

    def test_divides_zero(self):
        # given a zero dividend and non-zero divisor
        # when divided
        # then zero is returned
        self.assertEqual(divide(0, 5), 0.0)

    def test_divide_by_zero_raises(self):
        # given a zero divisor
        # when divided
        # then a ValueError with message "division by zero" is raised
        with self.assertRaises(ValueError) as context:
            divide(5, 0)
        self.assertEqual(str(context.exception), "division by zero")


if __name__ == "__main__":
    unittest.main()
