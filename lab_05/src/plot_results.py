from __future__ import annotations

"""Визуализация результатов (ЛР-05).

Требуемые графики:
1) Распределение коллизий для разных хеш-функций (simple/polynomial/djb2)
2) Время delete vs коэффициент заполнения
3) Время insert vs коэффициент заполнения
4) Время search vs коэффициент заполнения
"""

import csv
import random
import string
from pathlib import Path
from typing import Callable, Dict, List, Tuple

import matplotlib.pyplot as plt

from hash_functions import djb2_hash, polynomial_hash, simple_sum_hash


def read_results(path: Path) -> List[dict]:
    with path.open("r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def make_keys(n: int, seed: int = 123, length: int = 14) -> List[str]:
    rnd = random.Random(seed)
    alphabet = string.ascii_letters + string.digits
    return ["".join(rnd.choice(alphabet) for _ in range(length)) for _ in range(n)]


def bucket_loads(hash_fn: Callable[[str], int], capacity: int, keys: List[str]) -> List[int]:
    loads = [0] * capacity
    for k in keys:
        loads[hash_fn(k) % capacity] += 1
    return loads


def plot_collision_distribution(report_dir: Path) -> None:
    cap = 2000
    keys = make_keys(50_000)

    loads = {
        "Simple Hash": bucket_loads(simple_sum_hash, cap, keys),
        "Polynomial Hash": bucket_loads(polynomial_hash, cap, keys),
        "DJB2 Hash": bucket_loads(djb2_hash, cap, keys),
    }

    # Чтобы график был читаемым, строим "плотность" как линию по индексу корзины
    x = list(range(cap))
    plt.figure(figsize=(12, 6))
    for name, y in loads.items():
        plt.plot(x, y, label=name)

    plt.xlabel("Индекс корзины")
    plt.ylabel("Число ключей в корзине")
    plt.title("Распределение коллизий/попаданий по корзинам для разных хеш-функций")
    plt.grid(True, which="both", linestyle="--", linewidth=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(report_dir / "collision_distribution_hashes.png", dpi=300, bbox_inches="tight")
    plt.close()


def plot_time_vs_alpha(report_dir: Path, rows: List[dict], op: str, filename: str, title: str) -> None:
    tables = sorted({r["table"] for r in rows})
    # для соответствия образцу обычно фиксируют одну "хорошую" хеш-функцию
    # (иначе график станет перегруженным). Берём djb2.
    plt.figure(figsize=(11, 6))
    for table in tables:
        selected = [
            r for r in rows
            if r["op"] == op and r["table"] == table and r["hash_fn"] == "djb2"
        ]
        selected.sort(key=lambda r: float(r["alpha"]))
        xs = [float(r["alpha"]) for r in selected]
        ys = [float(r["time_ms"]) for r in selected]
        plt.plot(xs, ys, marker="o", label=table)

    plt.xlabel("Коэффициент заполнения (α)")
    plt.ylabel("Среднее время операции, мс")
    plt.title(title)
    plt.grid(True, which="both", linestyle="--", linewidth=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(report_dir / filename, dpi=300, bbox_inches="tight")
    plt.close()


def main() -> None:
    report_dir = Path("report")
    results_csv = report_dir / "results.csv"
    if not results_csv.exists():
        raise FileNotFoundError("Сначала запусти experiment.py (нет report/results.csv)")

    rows = read_results(results_csv)

    # 1) распределение коллизий / попаданий по корзинам для хеш-функций
    plot_collision_distribution(report_dir)

    # 2-4) время операций vs alpha (по таблицам, hash_fn = djb2)
    plot_time_vs_alpha(
        report_dir,
        rows,
        op="delete",
        filename="time_delete_vs_alpha.png",
        title="Зависимость времени delete от коэффициента заполнения",
    )
    plot_time_vs_alpha(
        report_dir,
        rows,
        op="insert",
        filename="time_insert_vs_alpha.png",
        title="Зависимость времени insert от коэффициента заполнения",
    )
    plot_time_vs_alpha(
        report_dir,
        rows,
        op="search",
        filename="time_search_vs_alpha.png",
        title="Зависимость времени search от коэффициента заполнения",
    )

    print("Saved plots into report/")


if __name__ == "__main__":
    main()
