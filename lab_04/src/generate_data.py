from __future__ import annotations

"""Генерация тестовых данных (random/sorted/reversed/almost_sorted)."""

import random
from typing import List


def gen_random(n: int, seed: int = 42, lo: int = 0, hi: int = 10**6) -> List[int]:
    random.seed(seed)
    return [random.randint(lo, hi) for _ in range(n)]


def gen_sorted(n: int) -> List[int]:
    return list(range(n))


def gen_reversed(n: int) -> List[int]:
    return list(range(n, 0, -1))


def gen_almost_sorted(n: int, seed: int = 42, disorder_ratio: float = 0.05) -> List[int]:
    random.seed(seed)
    arr = list(range(n))
    swaps = max(1, int(n * disorder_ratio))
    for _ in range(swaps):
        i = random.randrange(n)
        j = random.randrange(n)
        arr[i], arr[j] = arr[j], arr[i]
    return arr


def generate(kind: str, n: int, seed: int = 42) -> List[int]:
    kind = kind.lower()
    if kind == "random":
        return gen_random(n, seed=seed)
    if kind == "sorted":
        return gen_sorted(n)
    if kind == "reversed":
        return gen_reversed(n)
    if kind == "almost_sorted":
        return gen_almost_sorted(n, seed=seed)
    raise ValueError(f"Unknown kind: {kind}")
