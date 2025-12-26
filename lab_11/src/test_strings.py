import unittest

from prefix_function import prefix_function
from z_function import z_function, z_search
from kmp_search import kmp_search
from string_matching import rabin_karp_search, minimal_period, is_cyclic_shift


class TestStringAlgorithms(unittest.TestCase):
    def test_prefix_function(self):
        self.assertEqual(prefix_function("aaaa"), [0, 1, 2, 3])
        self.assertEqual(prefix_function("abacaba"), [0, 0, 1, 0, 1, 2, 3])

    def test_z_function(self):
        self.assertEqual(z_function("aaaa"), [0, 3, 2, 1])
        self.assertEqual(z_function("abacaba"), [0, 0, 1, 0, 3, 0, 1])

    def test_kmp_search(self):
        self.assertEqual(kmp_search("ababa", "aba"), [0, 2])
        self.assertEqual(kmp_search("aaaaa", "aa"), [0, 1, 2, 3])
        self.assertEqual(kmp_search("abc", "d"), [])

    def test_z_search(self):
        self.assertEqual(z_search("ababa", "aba"), [0, 2])
        self.assertEqual(z_search("aaaaa", "aa"), [0, 1, 2, 3])
        self.assertEqual(z_search("abc", "d"), [])

    def test_rabin_karp(self):
        self.assertEqual(rabin_karp_search("ababa", "aba"), [0, 2])
        self.assertEqual(rabin_karp_search("aaaaa", "aa"), [0, 1, 2, 3])
        self.assertEqual(rabin_karp_search("abc", "d"), [])

    def test_period(self):
        self.assertEqual(minimal_period("ababab"), 2)
        self.assertEqual(minimal_period("aaaa"), 1)
        self.assertEqual(minimal_period("abcab"), 5)

    def test_cyclic_shift(self):
        self.assertTrue(is_cyclic_shift("abcd", "cdab"))
        self.assertFalse(is_cyclic_shift("abcd", "acbd"))
        self.assertTrue(is_cyclic_shift("", ""))


if __name__ == "__main__":
    unittest.main()
