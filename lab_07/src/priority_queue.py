from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Optional, TypeVar, Tuple

from heap import Heap

T = TypeVar("T")


@dataclass(frozen=True)
class _PQItem(Generic[T]):
    priority: int
    order: int
    value: T

    def __lt__(self, other: "_PQItem[T]") -> bool:
        # min-heap: меньший priority — выше; при равенстве сохраняем FIFO по order
        if self.priority != other.priority:
            return self.priority < other.priority
        return self.order < other.order


class PriorityQueue(Generic[T]):
    """Приоритетная очередь на основе min-heap.

    enqueue: O(log n)
    dequeue: O(log n)
    peek:    O(1)
    """

    def __init__(self) -> None:
        self._heap: Heap[_PQItem[T]] = Heap(is_min=True)
        self._counter = 0

    def __len__(self) -> int:
        return len(self._heap)

    def is_empty(self) -> bool:
        return self._heap.is_empty()

    def enqueue(self, item: T, priority: int) -> None:
        self._heap.insert(_PQItem(priority=priority, order=self._counter, value=item))
        self._counter += 1

    def dequeue(self) -> T:
        return self._heap.extract().value

    def peek(self) -> T:
        return self._heap.peek().value
