from __future__ import annotations

from typing import List, TypeVar

from heap import Heap, MaxHeap

T = TypeVar("T")


def heapsort(array: List[T]) -> List[T]:
    """Сортировка кучей с дополнительной памятью под кучу: O(n log n)."""
    h: Heap = Heap(is_min=True)
    h.build_heap(array)  # O(n)
    out: List[T] = []
    while not h.is_empty():
        out.append(h.extract())  # n раз O(log n)
    return out


def heapsort_inplace(array: List[T]) -> None:
    """In-place heapsort (на месте).

    Идея: строим max-heap в массиве, затем многократно меняем корень с последним
    элементом и восстанавливаем свойство кучи на укороченном префиксе.

    Сложность: O(n log n), память: O(1) доп.
    """

    def sift_down(a: List[T], i: int, size: int) -> None:
        while True:
            left = 2 * i + 1
            right = 2 * i + 2
            largest = i
            if left < size and a[left] > a[largest]:
                largest = left
            if right < size and a[right] > a[largest]:
                largest = right
            if largest == i:
                break
            a[i], a[largest] = a[largest], a[i]
            i = largest

    n = len(array)
    # build max-heap: O(n)
    for i in range((n - 2) // 2, -1, -1):
        sift_down(array, i, n)

    # extract max to the end: O(n log n)
    for end in range(n - 1, 0, -1):
        array[0], array[end] = array[end], array[0]
        sift_down(array, 0, end)
