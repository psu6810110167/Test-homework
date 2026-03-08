import unittest
import sys
import os

# Add the parent directory to sys.path to allow imports from 'src'
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.two_characters import alternate

class TestTwoCharacters(unittest.TestCase):
    def test_give_beabeefeab_should_return_5(self):
        text = "beabeefeab"
        expected = 5
        result = alternate(text)
        self.assertEqual(result, expected)

    def test_give_asdcbsdcagfsdbgdfanfghbsfdab_should_return_8(self):
        text = "asdcbsdcagfsdbgdfanfghbsfdab"
        expected = 8
        result = alternate(text)
        self.assertEqual(result, expected)

    def test_give_asvkugfiugfasdfghjkl_should_return_0(self):
        text = "asvkugfiugfasdfghjkl"
        expected = 0
        result = alternate(text)
        self.assertEqual(result, expected)
        
    def test_give_a_should_return_0(self):
        text = "a"
        expected = 0
        result = alternate(text)
        self.assertEqual(result, expected)
        
    def test_give_ab_should_return_2(self):
        text = "ab"
        expected = 2
        result = alternate(text)
        self.assertEqual(result, expected)

    def test_give_aba_should_return_3(self):
        text = "aba"
        expected = 3
        result = alternate(text)
        self.assertEqual(result, expected)

if __name__ == '__main__': # pragma: no cover
    unittest.main()
