import unittest
import sys
import os

# Add the parent directory to sys.path to allow imports from 'src'
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.caesar_cipher import caesarCipher

class TestCaesarCipher(unittest.TestCase):
    def test_give_middle_Outz_and_2_should_return_okffng_Qwvb(self):
        text = "middle-Outz"
        k = 2
        expected = "okffng-Qwvb"
        result = caesarCipher(text, k)
        self.assertEqual(result, expected)

    def test_give_Always_Look_on_the_Bright_Side_of_Life_and_5_should_return_Fqbfdx_Qttp_ts_ymj_Gwnlmy_Xnij_tk_Qnkj(self):
        text = "Always-Look-on-the-Bright-Side-of-Life"
        k = 5
        expected = "Fqbfdx-Qttp-ts-ymj-Gwnlmy-Xnij-tk-Qnkj"
        result = caesarCipher(text, k)
        self.assertEqual(result, expected)

    def test_give_abc_and_26_should_return_abc(self):
        text = "abc"
        k = 26
        expected = "abc"
        result = caesarCipher(text, k)
        self.assertEqual(result, expected)

    def test_give_XYZ_and_3_should_return_ABC(self):
        text = "XYZ"
        k = 3
        expected = "ABC"
        result = caesarCipher(text, k)
        self.assertEqual(result, expected)
        
    def test_give_special_characters_should_remain_unchanged(self):
        text = "!@#$%^&*()_+"
        k = 10
        expected = "!@#$%^&*()_+"
        result = caesarCipher(text, k)
        self.assertEqual(result, expected)

if __name__ == '__main__': # pragma: no cover
    unittest.main()
