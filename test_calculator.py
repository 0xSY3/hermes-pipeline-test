import unittest

from calculator import add, divide, multiply, power, product, subtract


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

    def test_multiplies_by_zero(self):
        # given any integer and zero
        # when multiplied
        # then zero is returned
        self.assertEqual(multiply(7, 0), 0)

    def test_multiplies_two_negative_numbers(self):
        # given two negative integers
        # when multiplied
        # then a positive product is returned
        self.assertEqual(multiply(-3, -4), 12)

    def test_multiplies_negative_and_positive(self):
        # given a negative and a positive integer
        # when multiplied
        # then a negative product is returned
        self.assertEqual(multiply(-3, 4), -12)


class TestDivide(unittest.TestCase):
    def test_divides_evenly(self):
        # given two integers that divide evenly
        # when divided
        # then the quotient is returned
        self.assertEqual(divide(10, 2), 5.0)

    def test_divides_to_fraction(self):
        # given two integers that do not divide evenly
        # when divided
        # then a float quotient is returned
        self.assertEqual(divide(1, 2), 0.5)

    def test_divide_by_zero_raises(self):
        # given a divisor of zero
        # when divided
        # then a ValueError is raised
        with self.assertRaises(ValueError):
            divide(5, 0)

    def test_zero_divided_by_number(self):
        # given a dividend of zero
        # when divided by a non-zero number
        # then zero is returned
        self.assertEqual(divide(0, 5), 0.0)


class TestPower(unittest.TestCase):
    def test_positive_integer_power(self):
        # given a positive base and exponent
        # when raised to a power
        # then the result is returned
        self.assertEqual(power(2, 3), 8)

    def test_zero_exponent(self):
        # given a non-zero base and an exponent of zero
        # when raised to a power
        # then one is returned
        self.assertEqual(power(5, 0), 1)

    def test_negative_exponent(self):
        # given a positive base and a negative exponent
        # when raised to a power
        # then a fraction is returned
        self.assertEqual(power(2, -1), 0.5)

    def test_zero_base_positive_exponent(self):
        # given a base of zero and a positive exponent
        # when raised to a power
        # then zero is returned
        self.assertEqual(power(0, 3), 0)


class TestProduct(unittest.TestCase):
    def test_product_of_positive_numbers(self):
        # given a list of positive integers
        # when the product is computed
        # then the multiplied result is returned
        self.assertEqual(product([2, 3, 4]), 24)

    def test_product_includes_zero(self):
        # given a list containing zero
        # when the product is computed
        # then zero is returned
        self.assertEqual(product([2, 0, 4]), 0)

    def test_product_of_empty_list(self):
        # given an empty list
        # when the product is computed
        # then the multiplicative identity is returned
        self.assertEqual(product([]), 1)

    def test_product_of_negative_numbers(self):
        # given a list containing negative integers
        # when the product is computed
        # then the signed result is returned
        self.assertEqual(product([-2, 3, -4]), 24)


if __name__ == '__main__':
    unittest.main()
