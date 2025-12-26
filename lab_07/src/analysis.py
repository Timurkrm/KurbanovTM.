from __future__ import annotations

import random
import timeit
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, List, Tuple

from heap import Heap, MinHeap
from heapsort import heapsort, heapsort_inplace


def _avg_time_ms(fn: Callable[[], None], repeats: int = 5) -> float:
    timer = timeit.Timer(fn)
    runs = timer.repeat(repeat=repeats, number=1)
    return (sum(runs) / repeats) * 1000.0


def _merge_sort(arr: List[int]) -> List[int]:
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = _merge_sort(arr[:mid])
    right = _merge_sort(arr[mid:])
    out: List[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def _quick_sort(arr: List[int]) -> List[int]:
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    less = [x for x in arr if x < pivot]
    eq = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]
    return _quick_sort(less) + eq + _quick_sort(greater)


def _ensure_report_dir() -> Path:
    report_dir = Path("report")
    report_dir.mkdir(exist_ok=True)
    return report_dir


def experiment_build_methods(sizes: List[int]) -> Tuple[List[float], List[float]]:
    """Сравнение построения кучи:
    1) последовательная вставка (n раз insert): O(n log n)
    2) build_heap (heapify): O(n)
    """
    insert_times: List[float] = []
    heapify_times: List[float] = []

    for n in sizes:
        data = [random.randint(1, 10**9) for _ in range(n)]

        def by_insert() -> None:
            h = Heap(is_min=True)
            for x in data:
                h.insert(x)

        def by_heapify() -> None:
            h = Heap(is_min=True)
            h.build_heap(data)

        insert_times.append(_avg_time_ms(by_insert))
        heapify_times.append(_avg_time_ms(by_heapify))

    return insert_times, heapify_times


def experiment_sort_comparison(sizes: List[int]) -> Tuple[List[float], List[float], List[float]]:
    """Сравнение Heapsort с QuickSort и MergeSort на случайных данных."""
    heap_times: List[float] = []
    quick_times: List[float] = []
    merge_times: List[float] = []

    for n in sizes:
        base = [random.randint(1, 10**9) for _ in range(n)]

        heap_times.append(_avg_time_ms(lambda b=base: heapsort(list(b))))
        quick_times.append(_avg_time_ms(lambda b=base: _quick_sort(list(b))))
        merge_times.append(_avg_time_ms(lambda b=base: _merge_sort(list(b))))

    return heap_times, quick_times, merge_times


def save_heap_tree_example(report_dir: Path) -> None:
    """Пример текстовой визуализации кучи (маленький размер)."""
    h = Heap(is_min=True)
    example = [7, 3, 9, 1, 4, 8, 2, 6, 5]
    h.build_heap(example)
    (report_dir / "heap_tree.txt").write_text(h.to_tree_string(), encoding="utf-8")


def plot_build_methods(report_dir: Path, sizes: List[int], insert_ms: List[float], heapify_ms: List[float]) -> None:
    try:
        import matplotlib.pyplot as plt
    except ModuleNotFoundError:
        print("matplotlib не установлен — графики не будут построены.")
        return

    plt.figure(figsize=(10, 6))
    plt.plot(sizes, insert_ms, marker="o", label="Последовательная вставка (O(n log n))")
    plt.plot(sizes, heapify_ms, marker="o", label="build_heap / heapify (O(n))")
    plt.xlabel("Размер массива (n)")
    plt.ylabel("Время построения кучи, мс")
    plt.title("Сравнение методов построения кучи")
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(report_dir / "build_heap_comparison.png", dpi=300)
    plt.close()


def plot_sort_comparison(report_dir: Path, sizes: List[int], heap_ms: List[float], quick_ms: List[float], merge_ms: List[float]) -> None:
    try:
        import matplotlib.pyplot as plt
    except ModuleNotFoundError:
        print("matplotlib не установлен — графики не будут построены.")
        return

    plt.figure(figsize=(10, 6))
    plt.plot(sizes, heap_ms, marker="o", label="Heapsort")
    plt.plot(sizes, quick_ms, marker="o", label="QuickSort")
    plt.plot(sizes, merge_ms, marker="o", label="MergeSort")
    plt.xlabel("Размер массива (n)")
    plt.ylabel("Время сортировки, мс")
    plt.title("Сравнение сортировок: Heapsort vs QuickSort vs MergeSort")
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(report_dir / "sorts_comparison.png", dpi=300)
    plt.close()


def run_all() -> None:
    report_dir = _ensure_report_dir()
    random.seed(42)

    # (1) Визуализация кучи
    save_heap_tree_example(report_dir)

    # (2) Эксперимент построения кучи
    build_sizes = [1000, 5000, 10000, 20000, 40000]
    insert_ms, heapify_ms = experiment_build_methods(build_sizes)
    plot_build_methods(report_dir, build_sizes, insert_ms, heapify_ms)

    # (3) Сравнение сортировок
    sort_sizes = [1000, 5000, 10000, 20000]
    heap_ms, quick_ms, merge_ms = experiment_sort_comparison(sort_sizes)
    plot_sort_comparison(report_dir, sort_sizes, heap_ms, quick_ms, merge_ms)

    print("Готово. Результаты в папке report/.")
