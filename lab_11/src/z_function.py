from __future__ import annotations

from typing import List


def z_function(s: str) -> List[int]:
    """Вычисление Z-функции для строки s.

    z[i] — длина наибольшего общего префикса строк s и s[i:].
    Обычно z[0] = 0.

    Время: O(n)
    Память: O(n)
    """
    n = len(s)
    z = [0] * n
    l = 0
    r = 0
    for i in range(1, n):
        if i <= r:
            z[i] = min(r - i + 1, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] - 1 > r:
            l = i
            r = i + z[i] - 1
    return z


def z_search(text: str, pattern: str) -> List[int]:
    """Поиск всех вхождений pattern в text с помощью Z-функции.

    Идея: считаем Z для строки pattern + '#' + text.
    В местах, где Z == len(pattern), найдено вхождение.

    Время: O(n + m)
    Память: O(n + m)
    """
    if pattern == "":
        return list(range(len(text) + 1))

    sep = "#"
    if sep in pattern or sep in text:
        # безопасно подобрать разделитель
        for c in map(chr, range(1, 256)):
            if c not in pattern and c not in text:
                sep = c
                break

    s = pattern + sep + text
    z = z_function(s)
    m = len(pattern)
    res: List[int] = []
    for i in range(m + 1, len(s)):
        if z[i] == m:
            res.append(i - (m + 1))
    return res
