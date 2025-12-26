import unittest
from dp_algorithms import (
    knapsack_01_dp_bottom_up,
    greedy_fractional_knapsack,
    fibonacci_top_down,
    fibonacci_bottom_up,
    lcs_length,
)


class TestDPAlgorithms(unittest.TestCase):

    def test_fibonacci(self):
        for n in range(10):
            self.assertEqual(
                fibonacci_top_down(n),
                fibonacci_bottom_up(n)
            )

    def test_knapsack_01_dp(self):
    items = [(60, 10), (100, 20), (120, 30)]
    self.assertEqual(knapsack_01_dp_bottom_up(items, 50), 220)

def test_greedy_fractional(self):
    items = [(60, 10), (100, 20), (120, 30)]
    self.assertAlmostEqual(greedy_fractional_knapsack(items, 50), 240.0)

def test_lcs(self):

        self.assertEqual(lcs_length("ABCBDAB", "BDCABA"), 4)


if __name__ == "__main__":
    unittest.main()
