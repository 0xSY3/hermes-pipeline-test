import unittest

from calculator import add, subtract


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


if __name__ == "__main__":
    unittest.main()
