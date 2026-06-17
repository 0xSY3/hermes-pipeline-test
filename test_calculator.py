import unittest

from calculator import add, subtract, power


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


class TestPower(unittest.TestCase):
    def test_positive_exponent(self):
        # given a positive integer exponent
        # when power is called
        # then the base is raised to that exponent
        self.assertEqual(power(2, 3), 8)

    def test_zero_exponent(self):
        # given an exponent of zero
        # when power is called
        # then the result is one
        self.assertEqual(power(5, 0), 1)

    def test_negative_exponent(self):
        # given a negative integer exponent
        # when power is called
        # then the reciprocal is returned
        self.assertEqual(power(2, -2), 0.25)

    def test_zero_base_with_positive_exponent(self):
        # given a zero base and positive exponent
        # when power is called
        # then zero is returned
        self.assertEqual(power(0, 5), 0)

    def test_zero_base_with_negative_exponent_raises(self):
        # given a zero base and negative exponent
        # when power is called
        # then a ZeroDivisionError is raised
        with self.assertRaises(ZeroDivisionError):
            power(0, -1)


if __name__ == "__main__":
    unittest.main()
