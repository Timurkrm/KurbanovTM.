from __future__ import annotations

import unittest

from hash_functions import djb2_hash, polynomial_hash, simple_sum_hash
from hash_table_chaining import HashTableChaining
from hash_table_open_addressing import HashTableDoubleHashing, HashTableLinearProbing


class TestChaining(unittest.TestCase):
    def test_insert_search_delete(self) -> None:
        t = HashTableChaining(capacity=8, hash_fn=simple_sum_hash)
        t.insert("a", 1)
        t.insert("b", 2)
        self.assertEqual(t.search("a"), 1)
        self.assertEqual(t.search("b"), 2)
        self.assertIsNone(t.search("missing"))
        self.assertTrue(t.delete("a"))
        self.assertIsNone(t.search("a"))
        self.assertFalse(t.delete("a"))

    def test_collision_handling(self) -> None:
        # ключи с одинаковой суммой кодов (аналогичная идея для демонстрации коллизий)
        t = HashTableChaining(capacity=4, hash_fn=simple_sum_hash)
        t.insert("ab", 1)
        t.insert("ba", 2)  # коллизия вероятна
        self.assertIn(t.search("ab"), (1, 2))
        self.assertEqual(t.search("ba"), 2)


class TestOpenAddressing(unittest.TestCase):
    def test_linear(self) -> None:
        t = HashTableLinearProbing(capacity=8, hash_fn=polynomial_hash)
        t.insert("a", 1)
        t.insert("b", 2)
        self.assertEqual(t.search("a"), 1)
        self.assertEqual(t.search("b"), 2)
        self.assertTrue(t.delete("a"))
        self.assertIsNone(t.search("a"))

    def test_double(self) -> None:
        t = HashTableDoubleHashing(
            capacity=8,
            hash_fn=djb2_hash,
            step_hash_fn=polynomial_hash,
        )
        t.insert("a", 1)
        t.insert("b", 2)
        self.assertEqual(t.search("a"), 1)
        self.assertEqual(t.search("b"), 2)
        self.assertTrue(t.delete("b"))
        self.assertIsNone(t.search("b"))


if __name__ == "__main__":
    unittest.main()
