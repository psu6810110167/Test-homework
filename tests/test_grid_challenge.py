import unittest
import sys
import os


sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.grid_challenge import gridChallenge

class TestGridChallenge(unittest.TestCase):
    def test_give_ebacd_fghij_olmkn_trpqs_xywuv_should_return_YES(self):
        grid = ['ebacd', 'fghij', 'olmkn', 'trpqs', 'xywuv']
        expected = "YES"
        result = gridChallenge(grid)
        self.assertEqual(result, expected)

    def test_give_mpxz_abcd_wlmf_should_return_NO(self):
        grid = ['mpxz', 'abcd', 'wlmf']
        expected = "NO"
        result = gridChallenge(grid)
        self.assertEqual(result, expected)

    def test_give_abc_hjk_mpq_rtv_should_return_YES(self):
        grid = ['abc', 'hjk', 'mpq', 'rtv']
        expected = "YES"
        result = gridChallenge(grid)
        self.assertEqual(result, expected)
        
    def test_give_a_should_return_YES(self):
        grid = ['a']
        expected = "YES"
        result = gridChallenge(grid)
        self.assertEqual(result, expected)

if __name__ == '__main__': 
    unittest.main()
