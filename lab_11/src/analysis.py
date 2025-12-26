from __future__ import annotations

import random
import timeit
from pathlib import Path
from typing import Callable, Dict, List, Tuple

from prefix_function import prefix_function
from z_function import z_function
from string_matching import find_all_occurrences


def avg_time_ms(fn: Callable[[], None], repeats: int = 7) -> float:
    t = timeit.Timer(fn)
    runs = t.repeat(repeat=repeats, number=1)
    return (sum(runs) / repeats) * 1000.0


def ensure_report_dir() -> Path:
    report = Path("report")
    report.mkdir(exist_ok=True)
    return report


def random_text(n: int, alphabet: str, seed: int) -> str:
    rnd = random.Random(seed)
    return "".join(rnd.choice(alphabet) for _ in range(n))


def periodic_text(n: int, period: int) -> str:
    base = ("ab" * ((period + 1) // 2))[:period]
    return (base * (n // period + 1))[:n]


def plot_time_vs_text_length(report: Path) -> None:
    """График: время поиска vs длина текста (фиксируем длину паттерна)."""
    sizes = [5_000, 10_000, 20_000, 40_000, 80_000]
    m = 50
    alphabet = "abcd"
    methods = ["kmp", "z", "rk"]
    times: Dict[str, List[float]] = {k: [] for k in methods}

    for n in sizes:
        text = random_text(n, alphabet, seed=10 + n)
        pattern = random_text(m, alphabet, seed=20 + n)

        for method in methods:
            times[method].append(avg_time_ms(lambda t=text, p=pattern, method=method:
                                             find_all_occurrences(t, p, method=method)))

    try:
        import matplotlib.pyplot as plt
    except ModuleNotFoundError:
        print("matplotlib не установлен — графики не будут построены.")
        return

    plt.figure(figsize=(10, 6))
    for method in methods:
        plt.plot(sizes, times[method], marker="o", label=method.upper())
    plt.xlabel("Длина текста (n)")
    plt.ylabel("Время поиска, мс")
    plt.title("Зависимость времени поиска от длины текста (|pattern| фикс.)")
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(report / "time_vs_text_length.png", dpi=300)
    plt.close()


def plot_time_vs_pattern_length(report: Path) -> None:
    """График: время поиска vs длина паттерна (фиксируем длину текста)."""
    n = 50_000
    sizes = [5, 10, 20, 40, 80, 120, 200]
    alphabet = "abcd"
    methods = ["kmp", "z", "rk"]
    times: Dict[str, List[float]] = {k: [] for k in methods}

    text = random_text(n, alphabet, seed=777)

    for m in sizes:
        pattern = random_text(m, alphabet, seed=888 + m)
        for method in methods:
            times[method].append(avg_time_ms(lambda t=text, p=pattern, method=method:
                                             find_all_occurrences(t, p, method=method)))

    try:
        import matplotlib.pyplot as plt
    except ModuleNotFoundError:
        print("matplotlib не установлен — графики не будут построены.")
        return

    plt.figure(figsize=(10, 6))
    for method in methods:
        plt.plot(sizes, times[method], marker="o", label=method.upper())
    plt.xlabel("Длина паттерна (m)")
    plt.ylabel("Время поиска, мс")
    plt.title("Зависимость времени поиска от длины паттерна (|text| фикс.)")
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(report / "time_vs_pattern_length.png", dpi=300)
    plt.close()


def visualize_prefix_and_z(report: Path) -> None:
    """Визуализация массивов префикс-функции и Z-функции для одной строки."""
    s = "abacababacababa"
    pi = prefix_function(s)
    z = z_function(s)

    try:
        import matplotlib.pyplot as plt
    except ModuleNotFoundError:
        print("matplotlib не установлен — графики не будут построены.")
        return

    xs = list(range(len(s)))

    plt.figure(figsize=(10, 4))
    plt.plot(xs, pi, marker="o")
    plt.xticks(xs, list(s))
    plt.xlabel("Символы строки")
    plt.ylabel("π[i]")
    plt.title("Визуализация префикс-функции")
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.tight_layout()
    plt.savefig(report / "prefix_visualization.png", dpi=300)
    plt.close()

    plt.figure(figsize=(10, 4))
    plt.plot(xs, z, marker="o")
    plt.xticks(xs, list(s))
    plt.xlabel("Символы строки")
    plt.ylabel("z[i]")
    plt.title("Визуализация Z-функции")
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.tight_layout()
    plt.savefig(report / "z_visualization.png", dpi=300)
    plt.close()


def run_all() -> None:
    report = ensure_report_dir()
    plot_time_vs_text_length(report)
    plot_time_vs_pattern_length(report)
    visualize_prefix_and_z(report)
    print("Готово. Результаты сохранены в папке report/.")
