from __future__ import annotations

import timeit
from typing import Dict, Optional, List
from pathlib import Path

import matplotlib.pyplot as plt

from recursion import fibonacci_naive


def fibonacci_memoized(n: int, cache: Optional[Dict[int, int]] = None) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    if cache is None:
        cache = {}
    if n in cache:
        return cache[n]
    if n <= 1:
        cache[n] = n
        return n
    cache[n] = fibonacci_memoized(n - 1, cache) + fibonacci_memoized(n - 2, cache)
    return cache[n]


def avg_time_ms(fn, repeats: int = 5) -> float:
    t = timeit.Timer(fn)
    runs = t.repeat(repeat=repeats, number=1)
    return (sum(runs) / repeats) * 1000


def main() -> None:
    report_dir = Path("report")
    report_dir.mkdir(exist_ok=True)

    ns = [5, 10, 15, 20, 25, 30, 35]
    naive_times: List[float] = []
    memo_times: List[float] = []

    print("n | naive (ms) | memo (ms)")
    print("---------------------------")

    for n in ns:
        t_naive = avg_time_ms(lambda n=n: fibonacci_naive(n))
        t_memo = avg_time_ms(lambda n=n: fibonacci_memoized(n, cache={}))

        naive_times.append(t_naive)
        memo_times.append(t_memo)

        print(f"{n:2d} | {t_naive:10.2f} | {t_memo:9.2f}")

    # Plot
    plt.figure(figsize=(10, 6))
    plt.plot(ns, naive_times, marker="o", label="Naive recursion")
    plt.plot(ns, memo_times, marker="o", label="Memoization")
    plt.xlabel("n")
    plt.ylabel("Time (ms)")
    plt.title("Сравнение производительности: наивная рекурсия vs мемоизация")
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.yticks(range(0, 1001, 100))
    plt.legend()
    plt.tight_layout()
    plt.savefig(report_dir / "fib_compare.png", dpi=300)
    plt.show()


if __name__ == "__main__":
    main()
