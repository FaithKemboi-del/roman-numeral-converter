import unittest
from roman_converter import roman_to_int

class TestRomanConverter(unittest.TestCase):

    def test_three(self):
        self.assertEqual(roman_to_int("III"), 3)

    def test_four(self):
        self.assertEqual(roman_to_int("IV"), 4)

    def test_fifty_eight(self):
        self.assertEqual(roman_to_int("LVIII"), 58)

    def test_nineteen_ninety_four(self):
        self.assertEqual(roman_to_int("MCMXCIV"), 1994)

if __name__ == '__main__':
    unittest.main()
