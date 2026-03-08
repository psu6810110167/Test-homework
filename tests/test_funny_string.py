import unittest
from src.funny_string import funnyString

class TestFunnyString(unittest.TestCase):
    def test_give_acxz_should_return_funny(self):
        text = "acxz"
        expected = "Funny"
        result = funnyString(text)
        self.assertEqual(result, expected)

    def test_give_bcxz_should_return_not_funny(self):
        text = "bcxz"
        expected = "Not Funny"
        result = funnyString(text)
        self.assertEqual(result, expected)

if __name__ == '__main__': # pragma: no cover
    unittest.main()