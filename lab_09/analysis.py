import random
import timeit
from pathlib import Path
from typing import List, Tuple

from dp_algorithms import (
    fibonacci_top_down,
    fibonacci_bottom_up,
    knapsack_01_dp_bottom_up,
    greedy_fractional_knapsack,
)


def avg_time_ms(fn, repeats: int = 7) -> float:
    times = timeit.repeat(fn, repeat=repeats, number=1)
    return sum(times) / repeats * 1000


def _ensure_report_dir() -> None:
    Path("report").mkdir(exist_ok=True)


def run_fibonacci_analysis() -> None:
    ns = [5, 10, 15, 20, 25, 30]
    top_down_times: List[float] = []
    bottom_up_times: List[float] = []

    for n in ns:
        top_down_times.append(avg_time_ms(lambda n=n: fibonacci_top_down(n)))
        bottom_up_times.append(avg_time_ms(lambda n=n: fibonacci_bottom_up(n)))

    try:
        import matplotlib.pyplot as plt
    except ModuleNotFoundError:
        print("matplotlib не установлен — графики не будут построены.")
        return

    plt.figure(figsize=(10, 6))
    plt.plot(ns, top_down_times, marker="o", label="Top-Down DP")
    plt.plot(ns, bottom_up_times, marker="o", label="Bottom-Up DP")
    plt.xlabel("n")
    plt.ylabel("Время выполнения (мс)")
    plt.title("Сравнение подходов ДП (Фибоначчи)")
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig("report/fibonacci_dp_comparison.png", dpi=300)
    plt.close()


def run_knapsack_dp_time_analysis() -> None:
    """График: время работы bottom-up ДП для 0-1 рюкзака.

    Меняем количество предметов n, а вместимость выбираем умеренной, чтобы график
    строился быстро на обычном ПК.
    """
    sizes = [10, 20, 30, 40, 60, 80, 100]
    capacity = 200  # фиксированная вместимость
    times: List[float] = []

    rnd = random.Random(42)
    for n in sizes:
        items = [(rnd.randint(10, 500), rnd.randint(5, 50)) for _ in range(n)]
        t = avg_time_ms(lambda it=items: knapsack_01_dp_bottom_up(it, capacity))
        times.append(t)

    try:
        import matplotlib.pyplot as plt
    except ModuleNotFoundError:
        print("matplotlib не установлен — графики не будут построены.")
        return

    plt.figure(figsize=(10, 6))
    plt.plot(sizes, times, marker="o")
    plt.xlabel("Количество предметов (n)")
    plt.ylabel("Время выполнения (мс)")
    plt.title("0-1 рюкзак (DP Bottom-Up): время работы")
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.tight_layout()
    plt.savefig("report/knapsack_dp_time.png", dpi=300)
    plt.close()


def run_greedy_vs_dp_comparison() -> None:
    """График сравнения результатов: жадный (дробный) vs 0-1 DP.

    Для набора тест-кейсов считаем значение:
    - greedy_fractional_knapsack (верхняя оценка для 0-1)
    - knapsack_01_dp_bottom_up (оптимум для 0-1)

    На графике видно, что жадный подход для дискретной задачи может давать
    значение, отличающееся от оптимального.
    """
    rnd = random.Random(123)
    test_cases = 25
    n_items = 15
    capacity = 60

    greedy_vals: List[float] = []
    dp_vals: List[int] = []

    for _ in range(test_cases):
        items = [(rnd.randint(10, 200), rnd.randint(5, 30)) for _ in range(n_items)]
        greedy_vals.append(greedy_fractional_knapsack(items, capacity))
        dp_vals.append(knapsack_01_dp_bottom_up(items, capacity))

    xs = list(range(1, test_cases + 1))

    try:
        import matplotlib.pyplot as plt
    except ModuleNotFoundError:
        print("matplotlib не установлен — графики не будут построены.")
        return

    plt.figure(figsize=(10, 6))
    plt.plot(xs, greedy_vals, marker="o", label="Жадный (дробный рюкзак)")
    plt.plot(xs, dp_vals, marker="o", label="0-1 рюкзак (DP, оптимум)")
    plt.xlabel("Номер тест-кейса")
    plt.ylabel("Суммарная стоимость")
    plt.title("Сравнение: жадный алгоритм vs 0-1 рюкзак (DP)")
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig("report/knapsack_greedy_vs_dp.png", dpi=300)
    plt.close()


def run_analysis() -> None:
    _ensure_report_dir()
    run_fibonacci_analysis()
    run_knapsack_dp_time_analysis()
    run_greedy_vs_dp_comparison()
    print("Готово. Графики сохранены в папке report/.")
