import unittest
from src.alternating import alternatingCharacters

class TestAlternating(unittest.TestCase):
    def test_give_AAAA_should_return_3(self):
        text = "AAAA"
        expected = 3
        result = alternatingCharacters(text)
        self.assertEqual(result, expected)

    def test_give_ABAB_should_return_0(self):
        text = "ABAB"
        expected = 0
        result = alternatingCharacters(text)
        self.assertEqual(result, expected)

if __name__ == '__main__':
    unittest.main()