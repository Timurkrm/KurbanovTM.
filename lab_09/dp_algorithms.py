from functools import lru_cache


def fibonacci_top_down(n: int) -> int:
    """Вычисление n-го числа Фибоначчи (нисходящее ДП с мемоизацией).
    Сложность: O(n)
    """
    @lru_cache(maxsize=None)
    def fib(k: int) -> int:
        if k <= 1:
            return k
        return fib(k - 1) + fib(k - 2)

    return fib(n)


def fibonacci_bottom_up(n: int) -> int:
    """Вычисление n-го числа Фибоначчи (восходящее ДП).
    Сложность: O(n)
    """
    if n <= 1:
        return n
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]


def lcs_length(a: str, b: str) -> int:
    """Длина наибольшей общей подпоследовательности (LCS).
    Сложность: O(n * m)
    """
    n, m = len(a), len(b)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[n][m]


def knapsack_01_dp_bottom_up(items: list[tuple[int, int]], capacity: int) -> int:
    """Точный алгоритм 0-1 рюкзака (Bottom-Up ДП).

    items: список предметов (стоимость, вес)
    capacity: вместимость рюкзака

    Временная сложность: O(n * capacity)
    Память: O(capacity) (оптимизированный вариант 1D)
    """
    dp = [0] * (capacity + 1)
    for value, weight in items:
        # идем с конца, чтобы каждый предмет использовался не более 1 раза
        for w in range(capacity, weight - 1, -1):
            candidate = dp[w - weight] + value
            if candidate > dp[w]:
                dp[w] = candidate
    return dp[capacity]


def greedy_fractional_knapsack(items: list[tuple[int, int]], capacity: int) -> float:
    """Жадный алгоритм для непрерывной (дробной) версии рюкзака.

    Для 0-1 версии этот подход не гарантирует оптимум, но используется для сравнения.
    Сложность: O(n log n)
    """
    if capacity <= 0:
        return 0.0
    items_sorted = sorted(items, key=lambda x: x[0] / x[1], reverse=True)
    total = 0.0
    remaining = capacity
    for value, weight in items_sorted:
        if remaining <= 0:
            break
        if weight <= remaining:
            total += value
            remaining -= weight
        else:
            total += value * (remaining / weight)
            remaining = 0
    return total
