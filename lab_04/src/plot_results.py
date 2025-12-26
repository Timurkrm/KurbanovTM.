from __future__ import annotations

"""Построение графиков и сводной таблицы по report/results.csv."""

import csv
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Tuple

import matplotlib.pyplot as plt

Row = Tuple[str, str, int, float]  # algo, kind, n, time_ms


def read_results(path: Path) -> List[Row]:
    rows: List[Row] = []
    with path.open("r", encoding="utf-8") as f:
        r = csv.DictReader(f)
        for line in r:
            rows.append((
                line["algorithm"],
                line["data_kind"],
                int(line["n"]),
                float(line["time_ms"]),
            ))
    return rows


def save_summary(path: Path, rows: List[Row]) -> None:
    pivot: Dict[tuple[str, int], Dict[str, float]] = defaultdict(dict)
    algos = sorted({a for a, _, _, _ in rows})
    for algo, kind, n, t in rows:
        pivot[(kind, n)][algo] = t

    keys = sorted(pivot.keys(), key=lambda x: (x[0], x[1]))
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["data_kind", "n", *algos])
        for kind, n in keys:
            w.writerow([kind, n, *[pivot[(kind, n)].get(a, "") for a in algos]])


def plot_time_vs_n_random(out_path: Path, rows: List[Row]) -> None:
    by_algo: Dict[str, List[tuple[int, float]]] = defaultdict(list)
    for algo, kind, n, t in rows:
        if kind == "random":
            by_algo[algo].append((n, t))

    plt.figure(figsize=(10, 6))
    for algo in sorted(by_algo.keys()):
        pts = sorted(by_algo[algo], key=lambda x: x[0])
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        plt.plot(xs, ys, marker="o", label=algo)

    plt.xlabel("Размер массива (n)")
    plt.ylabel("Время выполнения, мс")
    plt.title("Сравнение сортировок на случайных данных")
    plt.grid(True, which="both", linestyle="--", linewidth=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_time_by_kind_fixed_n(out_path: Path, rows: List[Row], fixed_n: int = 800) -> None:
    kinds = ["random", "sorted", "reversed", "almost_sorted"]
    algos = sorted({a for a, _, _, _ in rows})
    data: Dict[str, Dict[str, float]] = {k: {} for k in kinds}

    for algo, kind, n, t in rows:
        if n == fixed_n and kind in data:
            data[kind][algo] = t

    x = list(range(len(kinds)))
    width = 0.8 / max(1, len(algos))

    plt.figure(figsize=(12, 6))
    for idx, algo in enumerate(algos):
        ys = [data[k].get(algo, 0.0) for k in kinds]
        xs = [xi + idx * width for xi in x]
        plt.bar(xs, ys, width=width, label=algo)

    plt.xticks([xi + (len(algos) - 1) * width / 2 for xi in x], kinds)
    plt.xlabel("Тип данных")
    plt.ylabel("Время выполнения, мс")
    plt.title(f"Сравнение сортировок по типу данных (n={fixed_n})")
    plt.grid(True, axis="y", linestyle="--", linewidth=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()


def main() -> None:
    report_dir = Path(__file__).with_name("report")
    in_path = report_dir / "results.csv"
    if not in_path.exists():
        raise FileNotFoundError("Сначала запусти performance_test.py (нет report/results.csv)")

    rows = read_results(in_path)
    save_summary(report_dir / "summary_table.csv", rows)
    plot_time_vs_n_random(report_dir / "time_vs_n_random.png", rows)
    plot_time_by_kind_fixed_n(report_dir / "time_by_kind_n800.png", rows, fixed_n=800)
    print("Saved plots and summary into report/")


if __name__ == "__main__":
    main()
