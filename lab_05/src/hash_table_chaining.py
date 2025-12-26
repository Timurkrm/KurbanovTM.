from __future__ import annotations

"""Хеш-таблица: метод цепочек + динамическое масштабирование.

Средний случай:
  - insert/search/delete: O(1 + α), где α = size / capacity
Худший случай (все ключи в одной корзине):
  - insert/search/delete: O(n)
"""

from typing import Any, Callable, List, Optional, Tuple


class HashTableChaining:
    def __init__(
        self,
        capacity: int = 8,
        hash_fn: Optional[Callable[[str], int]] = None,
        max_load_factor: float = 0.75,
    ) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be > 0")
        if hash_fn is None:
            raise ValueError("hash_fn must be provided")

        self.capacity = self._next_pow2(capacity)
        self.hash_fn = hash_fn
        self.max_load_factor = max_load_factor

        self.table: List[List[Tuple[str, Any]]] = [[] for _ in range(self.capacity)]
        self.size = 0
        self.collisions = 0

    @staticmethod
    def _next_pow2(x: int) -> int:
        p = 1
        while p < x:
            p <<= 1
        return p

    @property
    def load_factor(self) -> float:
        return self.size / self.capacity

    def _index(self, key: str) -> int:
        return self.hash_fn(key) % self.capacity

    def _resize(self, new_capacity: int) -> None:
        old_items = [(k, v) for bucket in self.table for (k, v) in bucket]
        self.capacity = self._next_pow2(new_capacity)
        self.table = [[] for _ in range(self.capacity)]
        self.size = 0
        # collisions не обнуляем — хотим видеть суммарные коллизии за эксперимент

        for k, v in old_items:
            self._insert_no_resize(k, v)

    def _insert_no_resize(self, key: str, value: Any) -> None:
        idx = self._index(key)
        bucket = self.table[idx]

        if bucket:
            self.collisions += 1

        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self.size += 1

    def insert(self, key: str, value: Any) -> None:
        """Вставка/обновление.

        Средний: O(1 + α), худший: O(n)
        """
        if self.load_factor >= self.max_load_factor:
            self._resize(self.capacity * 2)
        self._insert_no_resize(key, value)

    def search(self, key: str) -> Optional[Any]:
        """Поиск.

        Средний: O(1 + α), худший: O(n)
        """
        idx = self._index(key)
        for k, v in self.table[idx]:
            if k == key:
                return v
        return None

    def delete(self, key: str) -> bool:
        """Удаление.

        Средний: O(1 + α), худший: O(n)
        """
        idx = self._index(key)
        bucket = self.table[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.size -= 1
                return True
        return False
