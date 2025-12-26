from __future__ import annotations

"""ЛР-05: Хеш-функции для строковых ключей.

1) simple_sum_hash: сумма кодов символов — быстро, но качество распределения низкое
   (анаграммы/похожие строки часто коллизируют).
2) polynomial_hash: полиномиальный хеш — обычно распределяет заметно лучше.
3) djb2_hash: DJB2 (Bernstein) — классический быстрый хеш с хорошим распределением
   для учебных экспериментов.
"""


def simple_sum_hash(key: str) -> int:
    """Сумма кодов символов (плохое распределение)."""
    total = 0
    for ch in key:
        total += ord(ch)
    return total


def polynomial_hash(key: str, base: int = 31) -> int:
    """Полиномиальный хеш (лучше распределение)."""
    h = 0
    for ch in key:
        h = h * base + ord(ch)
    return h


def djb2_hash(key: str) -> int:
    """DJB2 (Bernstein): обычно хорошее распределение."""
    h = 5381
    for ch in key:
        h = ((h << 5) + h) + ord(ch)  # h*33 + ord(ch)
    return h
