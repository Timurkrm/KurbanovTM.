from __future__ import annotations

from typing import List


def prefix_function(s: str) -> List[int]:
    """Вычисление префикс-функции π для строки s.

    π[i] — длина наибольшего собственного префикса строки s,
    который является суффиксом подстроки s[0..i].

    Время: O(n)
    Память: O(n)
    """
    n = len(s)
    pi = [0] * n
    j = 0
    for i in range(1, n):
        while j > 0 and s[i] != s[j]:
            j = pi[j - 1]
        if s[i] == s[j]:
            j += 1
        pi[i] = j
    return pi
