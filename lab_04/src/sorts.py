from __future__ import annotations

"""
Тема 04: Алгоритмы сортировки.

Реализованы 5 алгоритмов:
- bubble_sort
- selection_sort
- insertion_sort
- merge_sort
- quick_sort (in-place, median-of-three pivot)

Функции возвращают новый отсортированный список (quick_sort сортирует копию).
"""

from typing import List


def bubble_sort(data: List[int]) -> List[int]:
    """Сортировка пузырьком.

    Время: best O(n) (с оптимизацией), avg O(n^2), worst O(n^2)
    Память: O(1) доп.
    """
    arr = data.copy()
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def selection_sort(data: List[int]) -> List[int]:
    """Сортировка выбором.

    Время: best/avg/worst O(n^2)
    Память: O(1) доп.
    """
    arr = data.copy()
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def insertion_sort(data: List[int]) -> List[int]:
    """Сортировка вставками.

    Время: best O(n), avg/worst O(n^2)
    Память: O(1) доп.
    """
    arr = data.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(data: List[int]) -> List[int]:
    """Сортировка слиянием.

    Время: best/avg/worst O(n log n)
    Память: O(n) доп.
    """
    n = len(data)
    if n <= 1:
        return data.copy()
    mid = n // 2
    left = merge_sort(data[:mid])
    right = merge_sort(data[mid:])

    merged: List[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort(data: List[int]) -> List[int]:
    """Быстрая сортировка (in-place на копии).

    Время: avg O(n log n), worst O(n^2)
    Память: O(log n) (стек рекурсии)
    """
    arr = data.copy()
    quick_sort_inplace(arr, 0, len(arr) - 1)
    return arr


def quick_sort_inplace(arr: List[int], lo: int, hi: int) -> None:
    if lo >= hi:
        return

    pivot_idx = _median_of_three(arr, lo, hi)
    arr[pivot_idx], arr[hi] = arr[hi], arr[pivot_idx]
    p = _partition(arr, lo, hi)

    quick_sort_inplace(arr, lo, p - 1)
    quick_sort_inplace(arr, p + 1, hi)


def _median_of_three(arr: List[int], lo: int, hi: int) -> int:
    mid = (lo + hi) // 2
    a, b, c = arr[lo], arr[mid], arr[hi]
    if a <= b <= c or c <= b <= a:
        return mid
    if b <= a <= c or c <= a <= b:
        return lo
    return hi


def _partition(arr: List[int], lo: int, hi: int) -> int:
    pivot = arr[hi]
    i = lo
    for j in range(lo, hi):
        if arr[j] <= pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
    arr[i], arr[hi] = arr[hi], arr[i]
    return i
