from __future__ import annotations

"""Хеш-таблица: открытая адресация.

Реализовано:
  - линейное пробирование (Linear Probing)
  - двойное хеширование (Double Hashing)

Средний случай (при умеренном коэффициенте заполнения α):
  - insert/search/delete: O(1)
Худший случай:
  - insert/search/delete: O(n)
"""

from typing import Any, Callable, Optional, Tuple

_TOMBSTONE = object()


class HashTableLinearProbing:
    def __init__(
        self,
        capacity: int = 8,
        hash_fn: Optional[Callable[[str], int]] = None,
        max_load_factor: float = 0.7,
    ) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be > 0")
        if hash_fn is None:
            raise ValueError("hash_fn must be provided")

        self.capacity = self._next_pow2(capacity)
        self.hash_fn = hash_fn
        self.max_load_factor = max_load_factor

        self.keys = [None] * self.capacity
        self.values = [None] * self.capacity
        self.size = 0
        self.used = 0  # включая tombstone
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

    def _maybe_resize(self) -> None:
        if self.used / self.capacity >= self.max_load_factor:
            self._resize(self.capacity * 2)

    def _resize(self, new_capacity: int) -> None:
        old = [(k, self.search(k)) for k in self.keys if isinstance(k, str)]
        self.capacity = self._next_pow2(new_capacity)
        self.keys = [None] * self.capacity
        self.values = [None] * self.capacity
        self.size = 0
        self.used = 0

        for k, v in old:
            self.insert(k, v, count_collisions=False)

    def insert(self, key: str, value: Any, *, count_collisions: bool = True) -> None:
        """insert: средний O(1), худший O(n)"""
        self._maybe_resize()
        idx = self.hash_fn(key) % self.capacity
        first_tombstone = None

        for _ in range(self.capacity):
            k = self.keys[idx]
            if k is None:
                if first_tombstone is not None:
                    idx = first_tombstone
                self.keys[idx] = key
                self.values[idx] = value
                self.size += 1
                self.used += 1
                return

            if k is _TOMBSTONE:
                if first_tombstone is None:
                    first_tombstone = idx
                idx = (idx + 1) % self.capacity
                continue

            if k == key:
                self.values[idx] = value
                return

            if count_collisions:
                self.collisions += 1
            idx = (idx + 1) % self.capacity

        # если дошли сюда — таблица переполнена
        self._resize(self.capacity * 2)
        self.insert(key, value, count_collisions=False)

    def search(self, key: str) -> Optional[Any]:
        """search: средний O(1), худший O(n)"""
        idx = self.hash_fn(key) % self.capacity
        for _ in range(self.capacity):
            k = self.keys[idx]
            if k is None:
                return None
            if k is not _TOMBSTONE and k == key:
                return self.values[idx]
            idx = (idx + 1) % self.capacity
        return None

    def delete(self, key: str) -> bool:
        """delete: средний O(1), худший O(n)"""
        idx = self.hash_fn(key) % self.capacity
        for _ in range(self.capacity):
            k = self.keys[idx]
            if k is None:
                return False
            if k is not _TOMBSTONE and k == key:
                self.keys[idx] = _TOMBSTONE
                self.values[idx] = None
                self.size -= 1
                return True
            idx = (idx + 1) % self.capacity
        return False


class HashTableDoubleHashing:
    def __init__(
        self,
        capacity: int = 8,
        hash_fn: Optional[Callable[[str], int]] = None,
        step_hash_fn: Optional[Callable[[str], int]] = None,
        max_load_factor: float = 0.7,
    ) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be > 0")
        if hash_fn is None or step_hash_fn is None:
            raise ValueError("hash_fn and step_hash_fn must be provided")

        self.capacity = self._next_pow2(capacity)
        self.hash_fn = hash_fn
        self.step_hash_fn = step_hash_fn
        self.max_load_factor = max_load_factor

        self.keys = [None] * self.capacity
        self.values = [None] * self.capacity
        self.size = 0
        self.used = 0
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

    def _maybe_resize(self) -> None:
        if self.used / self.capacity >= self.max_load_factor:
            self._resize(self.capacity * 2)

    def _resize(self, new_capacity: int) -> None:
        old = [(k, self.search(k)) for k in self.keys if isinstance(k, str)]
        self.capacity = self._next_pow2(new_capacity)
        self.keys = [None] * self.capacity
        self.values = [None] * self.capacity
        self.size = 0
        self.used = 0

        for k, v in old:
            self.insert(k, v, count_collisions=False)

    def _step(self, key: str) -> int:
        # step должен быть != 0; используем cap-1, чтобы шаг был в [1, cap-1]
        return 1 + (self.step_hash_fn(key) % (self.capacity - 1))

    def insert(self, key: str, value: Any, *, count_collisions: bool = True) -> None:
        """insert: средний O(1), худший O(n)"""
        self._maybe_resize()
        start = self.hash_fn(key) % self.capacity
        step = self._step(key)
        first_tombstone = None

        for probe in range(self.capacity):
            idx = (start + probe * step) % self.capacity
            k = self.keys[idx]

            if k is None:
                if first_tombstone is not None:
                    idx = first_tombstone
                self.keys[idx] = key
                self.values[idx] = value
                self.size += 1
                self.used += 1
                return

            if k is _TOMBSTONE:
                if first_tombstone is None:
                    first_tombstone = idx
                continue

            if k == key:
                self.values[idx] = value
                return

            if count_collisions:
                self.collisions += 1

        self._resize(self.capacity * 2)
        self.insert(key, value, count_collisions=False)

    def search(self, key: str) -> Optional[Any]:
        """search: средний O(1), худший O(n)"""
        start = self.hash_fn(key) % self.capacity
        step = self._step(key)

        for probe in range(self.capacity):
            idx = (start + probe * step) % self.capacity
            k = self.keys[idx]
            if k is None:
                return None
            if k is not _TOMBSTONE and k == key:
                return self.values[idx]
        return None

    def delete(self, key: str) -> bool:
        """delete: средний O(1), худший O(n)"""
        start = self.hash_fn(key) % self.capacity
        step = self._step(key)

        for probe in range(self.capacity):
            idx = (start + probe * step) % self.capacity
            k = self.keys[idx]
            if k is None:
                return False
            if k is not _TOMBSTONE and k == key:
                self.keys[idx] = _TOMBSTONE
                self.values[idx] = None
                self.size -= 1
                return True
        return False
