from __future__ import annotations

from typing import List, Optional, TypeVar, Callable

T = TypeVar("T")


class Heap:
    """Универсальная бинарная куча на основе массива (array-based).

    Параметр is_min определяет тип кучи:
    - True  -> Min-Heap (корень — минимум)
    - False -> Max-Heap (корень — максимум)

    Индексы в массиве:
    parent(i) = (i - 1) // 2
    left(i)   = 2*i + 1
    right(i)  = 2*i + 2
    """

    def __init__(self, is_min: bool = True) -> None:
        self._data: List[T] = []
        self._is_min = is_min

    def __len__(self) -> int:
        return len(self._data)  # O(1)

    def is_empty(self) -> bool:
        return len(self._data) == 0  # O(1)

    def peek(self) -> T:
        """Просмотр корня: O(1)."""
        if not self._data:
            raise IndexError("heap is empty")
        return self._data[0]

    def _higher_priority(self, a: T, b: T) -> bool:
        """Возвращает True, если a должен быть выше b в куче."""
        return a < b if self._is_min else a > b

    def insert(self, value: T) -> None:
        """Вставка элемента: O(log n) (sift-up)."""
        self._data.append(value)  # амортизированное O(1)
        self._sift_up(len(self._data) - 1)  # O(log n)

    def extract(self) -> T:
        """Извлечение корня: O(log n) (sift-down)."""
        if not self._data:
            raise IndexError("heap is empty")
        root = self._data[0]
        last = self._data.pop()  # O(1)
        if self._data:
            self._data[0] = last  # O(1)
            self._sift_down(0)  # O(log n)
        return root

    def build_heap(self, array: List[T]) -> None:
        """Построение кучи из массива (heapify): O(n)."""
        self._data = list(array)  # O(n)
        # sift-down от последнего родителя к корню
        for i in range((len(self._data) - 2) // 2, -1, -1):
            self._sift_down(i)  # суммарно O(n)

    def _sift_up(self, index: int) -> None:
        """Всплытие: O(log n)."""
        i = index
        while i > 0:
            p = (i - 1) // 2
            if self._higher_priority(self._data[i], self._data[p]):
                self._data[i], self._data[p] = self._data[p], self._data[i]
                i = p
            else:
                break

    def _sift_down(self, index: int) -> None:
        """Погружение: O(log n)."""
        n = len(self._data)
        i = index
        while True:
            left = 2 * i + 1
            right = 2 * i + 2
            best = i

            if left < n and self._higher_priority(self._data[left], self._data[best]):
                best = left
            if right < n and self._higher_priority(self._data[right], self._data[best]):
                best = right

            if best == i:
                break
            self._data[i], self._data[best] = self._data[best], self._data[i]
            i = best

    def as_list(self) -> List[T]:
        """Возвращает внутренний массив (копию): O(n)."""
        return list(self._data)

    def to_tree_string(self) -> str:
        """Текстовый вывод кучи уровнями (для небольших размеров): O(n)."""
        if not self._data:
            return "<empty heap>"
        lines: List[str] = []
        level = 0
        count = 0
        next_count = 1
        cur_line: List[str] = []
        for x in self._data:
            cur_line.append(str(x))
            count += 1
            if count == next_count:
                lines.append(f"level {level}: " + " ".join(cur_line))
                level += 1
                cur_line = []
                next_count *= 2
                count = 0
        if cur_line:
            lines.append(f"level {level}: " + " ".join(cur_line))
        return "\n".join(lines)


class MinHeap(Heap):
    def __init__(self) -> None:
        super().__init__(is_min=True)


class MaxHeap(Heap):
    def __init__(self) -> None:
        super().__init__(is_min=False)
