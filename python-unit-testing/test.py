import unittest
from fractions import Fraction

from my_sum import sum


class TestSum(unittest.TestCase):
    def test_list_int(self):
        numbers = [1, 2, 3]
        self.assertEqual(sum(numbers), 6)

    def test_list_fraction(self):
        numbers = [Fraction(1, 4), Fraction(1, 4), Fraction(2, 5)]
        self.assertEqual(sum(numbers), Fraction(9, 10))


if __name__ == "__main__":
    unittest.main()


# Test results
# The integer test passed because 1 + 2 + 3 equals 6.
# The fraction test first failed because it expected 1, but the function
# returned 9/10. The traceback pointed to the assertion that failed.
# After I changed the expected value to 9/10, both tests passed.
# The final OK means the function returned the expected sum for both lists.
