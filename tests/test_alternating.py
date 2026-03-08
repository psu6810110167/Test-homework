import unittest
from src.alternating import alternatingCharacters

class TestAlternating(unittest.TestCase):
    def test_give_AAAA_should_return_3(self):
        text = "AAAA"
        expected = 3
        result = alternatingCharacters(text)
        self.assertEqual(result, expected)

    def test_give_BABABA_should_return_0(self):
        text = "BABABA"
        expected = 0
        result = alternatingCharacters(text)
        self.assertEqual(result, expected)

    def test_give_AAABBB_should_return_4(self):
        text = "AAABBB"
        expected = 4
        result = alternatingCharacters(text)
        self.assertEqual(result, expected)

    def test_give_A_should_return_0(self):
        text = "A"
        expected = 0
        result = alternatingCharacters(text)
        self.assertEqual(result, expected)

if __name__ == '__main__': # pragma: no cover
    unittest.main()