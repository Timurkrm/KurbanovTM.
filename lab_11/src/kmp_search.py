from __future__ import annotations

from typing import List

from prefix_function import prefix_function


def kmp_search(text: str, pattern: str) -> List[int]:
    """Поиск всех вхождений pattern в text алгоритмом Кнута–Морриса–Пратта.

    Возвращает список индексов начала вхождений.

    Время: O(n + m)
    Память: O(m)
    """
    if pattern == "":
        # соглашение: пустая строка входит в каждую позицию
        return list(range(len(text) + 1))

    pi = prefix_function(pattern)
    res: List[int] = []

    j = 0  # сколько символов pattern совпало
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = pi[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            res.append(i - len(pattern) + 1)
            j = pi[j - 1]
    return res
