# performance_analysis.py
"""
Лабораторная работа 02: Эмпирический анализ производительности структур данных.

Требование: построить отдельные графики для разных сравнений.

Сравнения:
1) list.insert(0, x) (O(n)) vs LinkedList.insert_at_start(x) (O(1)) — 1000 вставок
2) Очередь: list.pop(0) (O(n)) vs deque.popleft() (O(1)) — 1000 удалений

Результаты:
- report/results.csv
- report/insert_comparison.png  (если matplotlib установлен)
- report/queue_comparison.png   (если matplotlib установлен)

Запуск:
    python performance_analysis.py
"""

from __future__ import annotations  # O(1)

import csv  # O(1)
import platform  # O(1)
import sys  # O(1)
import timeit  # O(1)
from collections import deque  # O(1)
from pathlib import Path  # O(1)
from typing import Callable, List, Optional, Tuple  # O(1)

from linked_list import LinkedList  # O(1)

try:
    import matplotlib.pyplot as plt  # O(1)
except ModuleNotFoundError:  # O(1)
    plt = None  # O(1)


def env_info() -> str:
    return (
        "Характеристики ПК/среды для тестирования:\n"
        f"- OS: {platform.platform()}\n"
        f"- Python: {sys.version.split()[0]}\n"
    )  # O(1)


def avg_time_ms(fn: Callable[[], None], repeats: int = 7) -> float:
    """Среднее время выполнения fn() в миллисекундах."""
    t = timeit.Timer(fn)  # O(1)
    runs = t.repeat(repeat=repeats, number=1)  # O(repeats)
    return (sum(runs) / repeats) * 1000.0  # O(repeats)
    # Итог: O(repeats)


# ------------------------ Сравнение вставки в начало ------------------------

def bench_insert_front_list(n: int, ops: int = 1000) -> float:
    """1000 вставок в начало list (insert(0, x))."""
    base = list(range(n))  # O(n)

    def run() -> None:
        a = base.copy()  # O(n)
        for i in range(ops):  # O(ops)
            a.insert(0, i)  # O(n) из-за сдвига

    return avg_time_ms(run)  # O(repeats)


def bench_insert_front_linked(n: int, ops: int = 1000) -> float:
    """1000 вставок в начало LinkedList (insert_at_start)."""
    base = list(range(n))  # O(n)

    def run() -> None:
        ll = LinkedList()  # O(1)
        for v in base:  # O(n)
            ll.insert_at_end(v)  # O(1)
        for i in range(ops):  # O(ops)
            ll.insert_at_start(i)  # O(1)

    return avg_time_ms(run)  # O(repeats)


# ------------------------ Сравнение очереди (dequeue) ------------------------

def bench_dequeue_list(n: int, ops: int = 1000) -> float:
    """1000 удалений из начала list (pop(0))."""
    base = list(range(n + ops))  # O(n)

    def run() -> None:
        a = base.copy()  # O(n)
        for _ in range(ops):  # O(ops)
            a.pop(0)  # O(n) из-за сдвига

    return avg_time_ms(run)  # O(repeats)


def bench_dequeue_deque(n: int, ops: int = 1000) -> float:
    """1000 удалений из начала deque (popleft)."""
    base = deque(range(n + ops))  # O(n)

    def run() -> None:
        d = deque(base)  # O(n)
        for _ in range(ops):  # O(ops)
            d.popleft()  # O(1)

    return avg_time_ms(run)  # O(repeats)


def ensure_dir(p: Path) -> None:
    p.mkdir(parents=True, exist_ok=True)  # O(1)


def write_csv(path: Path, rows: List[Tuple]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:  # O(1)
        w = csv.writer(f)  # O(1)
        w.writerow(["n", "list_insert0_ms", "linked_insert_start_ms", "list_pop0_ms", "deque_popleft_ms"])  # O(1)
        w.writerows(rows)  # O(R)


def plot_one(out_path: Path, xs: List[int], y1: List[float], y2: List[float], label1: str, label2: str, title: str) -> Optional[Path]:
    """Строит один график (две линии)."""
    if plt is None:  # O(1)
        return None  # O(1)

    plt.figure(figsize=(10, 6))  # O(1)
    plt.plot(xs, y1, marker="o", label=label1)  # O(n_points)
    plt.plot(xs, y2, marker="o", label=label2)  # O(n_points)
    plt.xlabel("Размер структуры (n)")  # O(1)
    plt.ylabel("Время (мс) на 1000 операций")  # O(1)
    plt.title(title)  # O(1)
    plt.grid(True, which="both", linestyle="--", linewidth=0.5)  # O(1)
    plt.legend()  # O(1)
    plt.tight_layout()  # O(1)
    plt.savefig(out_path, dpi=300, bbox_inches="tight")  # O(1)
    plt.close()  # O(1)
    return out_path  # O(1)


def main() -> None:
    print(env_info())  # O(1)

    out_dir = Path(__file__).with_name("report")  # O(1)
    ensure_dir(out_dir)  # O(1)

    sizes = [1_000, 2_000, 5_000, 10_000, 20_000, 50_000]  # O(1)
    rows: List[Tuple[int, float, float, float, float]] = []  # O(1)

    print("Замеры (время на 1000 операций, мс):")  # O(1)
    print("{:>8} {:>14} {:>18} {:>12} {:>14}".format("n", "list.insert(0)", "LinkedList.start", "list.pop(0)", "deque.popleft"))  # O(1)

    xs: List[int] = []  # O(1)
    ys_ins_list: List[float] = []  # O(1)
    ys_ins_ll: List[float] = []  # O(1)
    ys_pop_list: List[float] = []  # O(1)
    ys_pop_deque: List[float] = []  # O(1)

    for n in sizes:  # O(K)
        t_ins_list = bench_insert_front_list(n)  # O(repeats) + O(n*ops)
        t_ins_ll = bench_insert_front_linked(n)  # O(repeats) + O(n + ops)
        t_pop_list = bench_dequeue_list(n)  # O(repeats) + O(n*ops)
        t_pop_deque = bench_dequeue_deque(n)  # O(repeats) + O(n + ops)

        rows.append((n, t_ins_list, t_ins_ll, t_pop_list, t_pop_deque))  # O(1)

        xs.append(n)  # O(1)
        ys_ins_list.append(t_ins_list)  # O(1)
        ys_ins_ll.append(t_ins_ll)  # O(1)
        ys_pop_list.append(t_pop_list)  # O(1)
        ys_pop_deque.append(t_pop_deque)  # O(1)

        print("{:>8} {:>14.3f} {:>18.3f} {:>12.3f} {:>14.3f}".format(n, t_ins_list, t_ins_ll, t_pop_list, t_pop_deque))  # O(1)

    csv_path = out_dir / "results.csv"  # O(1)
    write_csv(csv_path, rows)  # O(R)

    insert_plot = plot_one(
        out_dir / "insert_comparison.png",
        xs,
        ys_ins_list,
        ys_ins_ll,
        "list.insert(0) 1000x (O(n))",
        "LinkedList.insert_at_start 1000x (O(1))",
        "Сравнение вставки в начало: list vs LinkedList",
    )

    queue_plot = plot_one(
        out_dir / "queue_comparison.png",
        xs,
        ys_pop_list,
        ys_pop_deque,
        "list.pop(0) 1000x (O(n))",
        "deque.popleft 1000x (O(1))",
        "Сравнение очереди (dequeue): list vs deque",
    )

    print("\nФайлы результатов:")  # O(1)
    print(f"- CSV: {csv_path}")  # O(1)
    if plt is None:
        print("- Графики не построены (matplotlib не установлен).")  # O(1)
        print("  Установка: python -m pip install matplotlib")  # O(1)
    else:
        print(f"- График вставки: {insert_plot}")  # O(1)
        print(f"- График очереди: {queue_plot}")  # O(1)


if __name__ == "__main__":
    main()
