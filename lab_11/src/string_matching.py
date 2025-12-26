from __future__ import annotations

from typing import List, Tuple

from kmp_search import kmp_search
from z_function import z_search
from prefix_function import prefix_function


def rabin_karp_search(text: str, pattern: str) -> List[int]:
    """Алгоритм Рабина–Карпа (дополнительный алгоритм).

    Используем полиномиальный хеш по модулю.
    В среднем работает быстро, но возможны коллизии, поэтому при совпадении хеша
    проверяем подстроку напрямую.

    Время (среднее): O(n + m)
    Время (худшее): O(n*m) при большом числе коллизий
    Память: O(1) доп.
    """
    if pattern == "":
        return list(range(len(text) + 1))
    n = len(text)
    m = len(pattern)
    if m > n:
        return []

    mod = 1_000_000_007
    base = 911382323  # фиксированная база (достаточно большая)
    # pow_base[m] понадобится для "вычитания" старшего разряда
    pow_m = pow(base, m - 1, mod)

    def norm(x: int) -> int:
        x %= mod
        return x + mod if x < 0 else x

    # хеши окна длины m
    hp = 0
    ht = 0
    for i in range(m):
        hp = (hp * base + ord(pattern[i])) % mod
        ht = (ht * base + ord(text[i])) % mod

    res: List[int] = []
    for i in range(n - m + 1):
        if ht == hp and text[i:i + m] == pattern:
            res.append(i)
        if i + m < n:
            # сдвиг окна: удалить text[i], добавить text[i+m]
            ht = norm(ht - ord(text[i]) * pow_m)
            ht = (ht * base + ord(text[i + m])) % mod
    return res


def find_all_occurrences(text: str, pattern: str, method: str = "kmp") -> List[int]:
    """Унифицированный интерфейс поиска всех вхождений."""
    method = method.lower()
    if method == "kmp":
        return kmp_search(text, pattern)
    if method == "z":
        return z_search(text, pattern)
    if method in {"rk", "rabin-karp", "rabin_karp"}:
        return rabin_karp_search(text, pattern)
    raise ValueError("Неизвестный метод поиска: используйте 'kmp', 'z' или 'rk'.")


def minimal_period(s: str) -> int:
    """Поиск минимального периода строки.

    Если строка s состоит из повторений подстроки длины p, то p — период.
    Используем префикс-функцию.

    Время: O(n)
    """
    n = len(s)
    if n == 0:
        return 0
    pi = prefix_function(s)
    p = n - pi[-1]
    if p != 0 and n % p == 0:
        return p
    return n


def is_cyclic_shift(a: str, b: str) -> bool:
    """Проверка, является ли b циклическим сдвигом a.

    b — циклический сдвиг a <=> b является подстрокой a+a и длины равны.
    Поиск выполняем KMP.

    Время: O(n)
    """
    if len(a) != len(b):
        return False
    if a == "" and b == "":
        return True
    return len(kmp_search(a + a, b)) > 0
