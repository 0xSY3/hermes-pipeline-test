import unittest

from calculator import add, greet, subtract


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


class TestGreet(unittest.TestCase):
    def test_greets_a_name(self):
        # given a non-empty name
        # when greeted
        # then a friendly greeting is returned
        self.assertEqual(greet("Alice"), "Hello, Alice!")

    def test_greets_with_empty_name(self):
        # given an empty string name
        # when greeted
        # then a greeting with an empty name is returned
        self.assertEqual(greet(""), "Hello, !")

    def test_greets_with_whitespace_name(self):
        # given a whitespace-only name
        # when greeted
        # then the whitespace is preserved in the greeting
        self.assertEqual(greet("  "), "Hello,   !")

    def test_greets_with_name_containing_spaces(self):
        # given a name containing spaces
        # when greeted
        # then the full name is included in the greeting
        self.assertEqual(greet("Alice Smith"), "Hello, Alice Smith!")

    def test_greet_rejects_non_string_name(self):
        # given a non-string value for name
        # when greeted
        # then a TypeError is raised
        with self.assertRaises(TypeError):
            greet(123)


if __name__ == "__main__":
    unittest.main()
