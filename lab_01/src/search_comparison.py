# search_comparison.py
from __future__ import annotations  # O(1)

import platform  # O(1)
import random  # O(1)
import sys  # O(1)
import timeit  # O(1)
from dataclasses import dataclass  # O(1)
from typing import Callable, Iterable, List, Optional, Sequence, Tuple  # O(1)

# Графики необязательны для запуска: если matplotlib не установлен, программа выполнит замеры
# и сохранит результаты в CSV.  # O(1)
try:  # O(1)
    import matplotlib.pyplot as plt  # O(1)
except ModuleNotFoundError:  # O(1)
    plt = None  # O(1)


def linear_search(arr: Sequence[int], target: int) -> int:
    """Линейный поиск элемента в массиве.

    Возвращает индекс найденного элемента или -1, если элемент не найден.
    Сложность: O(N) в худшем случае, где N = len(arr).
    """
    for i, value in enumerate(arr):  # O(N)
        if value == target:  # O(1)
            return i  # O(1)
    return -1  # O(1)
    # Итог: O(N)


def binary_search(arr: Sequence[int], target: int) -> int:
    """Бинарный поиск элемента в отсортированном массиве.

    Возвращает индекс найденного элемента или -1, если элемент не найден.
    Сложность: O(log N) в худшем случае, где N = len(arr).
    """
    left = 0  # O(1)
    right = len(arr) - 1  # O(1)

    while left <= right:  # O(log N)
        mid = (left + right) // 2  # O(1)
        mid_value = arr[mid]  # O(1)

        if mid_value == target:  # O(1)
            return mid  # O(1)
        if mid_value < target:  # O(1)
            left = mid + 1  # O(1)
        else:  # O(1)
            right = mid - 1  # O(1)

    return -1  # O(1)
    # Итог: O(log N)


def avg_time_us(func: Callable[[Sequence[int], int], int],
                arr: Sequence[int],
                target: int,
                repeats: int = 20) -> float:
    """Среднее время выполнения func(arr, target) в микросекундах."""
    timer = timeit.Timer(lambda: func(arr, target))  # O(1)
    seconds = timer.repeat(repeat=repeats, number=1)  # O(repeats)
    return (sum(seconds) / repeats) * 1_000_000  # O(repeats)
    # Итог: O(repeats)


@dataclass(frozen=True)  # O(1)
class Scenario:  # O(1)
    """Сценарий выбора целевого элемента."""  # O(1)
    name: str  # O(1)
    selector: Callable[[Sequence[int]], int]  # O(1)


def make_sorted_array(n: int) -> List[int]:
    """Создаёт отсортированный массив размера n (строго возрастающий)."""
    # Используем возрастающую последовательность, чтобы гарантировать сортировку.  # O(1)
    return list(range(0, n * 2, 2))  # O(N)


def save_csv(path: str,
             rows: List[Tuple[int, str, float, float]]) -> None:
    """Сохранить результаты в CSV: N, scenario, linear_us, binary_us."""
    with open(path, "w", encoding="utf-8") as f:  # O(1)
        f.write("N,scenario,linear_us,binary_us\n")  # O(1)
        for n, scen, t_lin, t_bin in rows:  # O(R) где R число строк
            f.write(f"{n},{scen},{t_lin:.3f},{t_bin:.3f}\n")  # O(1)
    # Итог: O(R)


def plot_results(rows: List[Tuple[int, str, float, float]]) -> None:
    """Построить 2 графика: линейный масштаб и логарифмический по Y (если matplotlib доступен)."""
    if plt is None:  # O(1)
        print("[INFO] matplotlib не установлен — пропускаю построение графиков.")  # O(1)
        return  # O(1)

    # Группируем по сценарию для наглядности.  # O(1)
    scenarios = sorted({sc for _, sc, _, _ in rows})  # O(R log R)
    sizes = sorted({n for n, _, _, _ in rows})  # O(R log R)

    # Для каждого сценария строим две линии (linear и binary).  # O(1)
    plt.figure(figsize=(10, 6))  # O(1)
    for sc in scenarios:  # O(S)
        xs = [n for n, s, _, _ in rows if s == sc]  # O(R)
        lin = [t_lin for n, s, t_lin, _ in rows if s == sc]  # O(R)
        bin_ = [t_bin for n, s, _, t_bin in rows if s == sc]  # O(R)

        plt.plot(xs, lin, marker="o", label=f"Linear — {sc}")  # O(len(xs))
        plt.plot(xs, bin_, marker="o", linestyle="--", label=f"Binary — {sc}")  # O(len(xs))

    plt.xlabel("Размер массива (N)")  # O(1)
    plt.ylabel("Время (мкс)")  # O(1)
    plt.title("Сравнение линейного и бинарного поиска (линейный масштаб)")  # O(1)
    plt.grid(True, which="both", linestyle="--", linewidth=0.5)  # O(1)
    plt.legend()  # O(1)
    plt.tight_layout()  # O(1)
    plt.savefig("search_time_linear_scale.png", dpi=300)  # O(1)

    # Логарифмический масштаб по оси Y: удобнее видеть O(log N).  # O(1)
    plt.figure(figsize=(10, 6))  # O(1)
    for sc in scenarios:  # O(S)
        xs = [n for n, s, _, _ in rows if s == sc]  # O(R)
        lin = [t_lin for n, s, t_lin, _ in rows if s == sc]  # O(R)
        bin_ = [t_bin for n, s, _, t_bin in rows if s == sc]  # O(R)

        plt.semilogy(xs, lin, marker="o", label=f"Linear — {sc}")  # O(len(xs))
        plt.semilogy(xs, bin_, marker="o", linestyle="--", label=f"Binary — {sc}")  # O(len(xs))

    plt.xlabel("Размер массива (N)")  # O(1)
    plt.ylabel("Время (мкс), log-scale")  # O(1)
    plt.title("Сравнение линейного и бинарного поиска (логарифмический масштаб по Y)")  # O(1)
    plt.grid(True, which="both", linestyle="--", linewidth=0.5)  # O(1)
    plt.legend()  # O(1)
    plt.tight_layout()  # O(1)
    plt.savefig("search_time_log_scale.png", dpi=300)  # O(1)
    # Итог plot_results: доминируют построения списков O(R) и сортировки O(R log R)


def print_pc_info() -> None:
    """Печать характеристик ОС/интерпретатора (для отчёта)."""
    print("Характеристики ПК для тестирования:")  # O(1)
    print(f"- OS: {platform.platform()}")  # O(1)
    print(f"- Python: {sys.version.split()[0]}")  # O(1)


def main() -> None:
    """Запуск экспериментов и (опционально) построение графиков."""
    print_pc_info()  # O(1)

    # Размеры массивов: 5+ значений, как в критериях (можно расширить).  # O(1)
    sizes = [1_000, 5_000, 10_000, 50_000, 100_000, 300_000]  # O(1)

    scenarios = [
        Scenario("first", lambda a: a[0]),  # O(1)
        Scenario("middle", lambda a: a[len(a) // 2]),  # O(1)
        Scenario("last", lambda a: a[-1]),  # O(1)
        Scenario("absent", lambda a: a[-1] + 1),  # O(1)
    ]  # O(1)

    rows: List[Tuple[int, str, float, float]] = []  # O(1)

    print("\nЗамеры времени поиска (усреднение по 20 запускам):")  # O(1)
    print("{:>10} {:>10} {:>14} {:>14}".format("N", "case", "linear (us)", "binary (us)"))  # O(1)

    for n in sizes:  # O(K), K — число размеров
        arr = make_sorted_array(n)  # O(N)

        # Чтобы уменьшить влияние случайных факторов, можно "прогреть" интерпретатор.  # O(1)
        _ = sum(arr[:10])  # O(1)

        for sc in scenarios:  # O(S)
            target = sc.selector(arr)  # O(1)
            t_lin = avg_time_us(linear_search, arr, target, repeats=20)  # O(repeats) + O(N)
            t_bin = avg_time_us(binary_search, arr, target, repeats=20)  # O(repeats) + O(log N)
            rows.append((n, sc.name, t_lin, t_bin))  # O(1)
            print("{:>10} {:>10} {:>14.3f} {:>14.3f}".format(n, sc.name, t_lin, t_bin))  # O(1)

    # Сохраняем CSV, чтобы результат был доступен даже без matplotlib.  # O(1)
    save_csv("search_benchmark_results.csv", rows)  # O(R)
    print("\n[INFO] Результаты сохранены в search_benchmark_results.csv")  # O(1)

    # Построение графиков (если доступно).  # O(1)
    plot_results(rows)  # O(R log R) + построение
    print("[INFO] Графики (если построены): search_time_linear_scale.png, search_time_log_scale.png")  # O(1)


if __name__ == "__main__":
    main()  # O(1) + main
