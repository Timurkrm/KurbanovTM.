import unittest

from greedy_algorithms import (
    Item,
    build_huffman_tree,
    coin_change_greedy,
    fractional_knapsack,
    generate_huffman_codes,
    huffman_decode,
    huffman_encode,
    interval_scheduling,
    knapsack_01_dp,
    kruskal_mst,
)


class TestIntervalScheduling(unittest.TestCase):
    def test_basic(self):
        intervals = [(0, 3), (1, 2), (3, 4), (2, 5), (5, 7)]
        chosen = interval_scheduling(intervals)
        # chosen should be non-overlapping
        for (s1, e1), (s2, e2) in zip(chosen, chosen[1:]):
            self.assertGreaterEqual(s2, e1)

        # maximal size for this set is 3: (1,2),(3,4),(5,7)
        self.assertEqual(len(chosen), 3)


class TestFractionalKnapsack(unittest.TestCase):
    def test_value(self):
        items = [Item(10, 60), Item(20, 100), Item(30, 120)]
        total, taken = fractional_knapsack(50, items)
        self.assertAlmostEqual(total, 240.0, places=6)  # known result for fractional
        self.assertTrue(any(t.fraction < 1.0 for t in taken))

    def test_01_dp(self):
        items = [Item(10, 60), Item(20, 100), Item(30, 120)]
        self.assertAlmostEqual(knapsack_01_dp(50, items), 220.0, places=6)


class TestCoinChange(unittest.TestCase):
    def test_us_like(self):
        denoms = [25, 10, 5, 1]
        res = coin_change_greedy(41, denoms)
        self.assertEqual(res, {25: 1, 10: 1, 5: 1, 1: 1})


class TestHuffman(unittest.TestCase):
    def test_encode_decode(self):
        freqs = {"a": 5, "b": 2, "c": 1}
        root = build_huffman_tree(freqs)
        codes = generate_huffman_codes(root)

        text = "abacaba"
        enc = huffman_encode(text, codes)
        dec = huffman_decode(enc, root)
        self.assertEqual(dec, text)


class TestMST(unittest.TestCase):
    def test_kruskal(self):
        # 4 vertices, simple connected graph
        edges = [
            (0, 1, 1.0),
            (1, 2, 2.0),
            (2, 3, 1.0),
            (0, 3, 4.0),
            (0, 2, 3.0),
        ]
        total, mst = kruskal_mst(4, edges)
        self.assertEqual(len(mst), 3)
        self.assertAlmostEqual(total, 1.0 + 1.0 + 2.0)


if __name__ == "__main__":
    unittest.main()
