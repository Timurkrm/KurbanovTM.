from __future__ import annotations

"""Замеры производительности сортировок. Пишет report/results.csv"""

import csv
import platform
import sys
import timeit
from pathlib import Path
from typing import Callable, Dict, List, Tuple

from generate_data import generate
from sorts import bubble_sort, insertion_sort, merge_sort, quick_sort, selection_sort

SortFn = Callable[[List[int]], List[int]]


def env_info() -> str:
    return (
        "Характеристики ПК/среды для тестирования:\n"
        f"- OS: {platform.platform()}\n"
        f"- Python: {sys.version.split()[0]}\n"
    )


def avg_time_ms(fn: Callable[[], None], repeats: int = 5) -> float:
    timer = timeit.Timer(fn)
    runs = timer.repeat(repeat=repeats, number=1)
    return (sum(runs) / repeats) * 1000.0


def is_sorted(arr: List[int]) -> bool:
    return all(arr[i] <= arr[i + 1] for i in range(len(arr) - 1))


def run_benchmarks(
    sizes: List[int],
    kinds: List[str],
    repeats: int = 5,
    seed: int = 42,
) -> List[Tuple[str, str, int, float]]:
    algos: Dict[str, SortFn] = {
        "bubble": bubble_sort,
        "selection": selection_sort,
        "insertion": insertion_sort,
        "merge": merge_sort,
        "quick": quick_sort,
    }

    rows: List[Tuple[str, str, int, float]] = []
    for n in sizes:
        for kind in kinds:
            base = generate(kind, n, seed=seed)
            for name, sorter in algos.items():

                def task() -> None:
                    res = sorter(base)
                    if not is_sorted(res):
                        raise AssertionError(f"{name} failed for n={n}, kind={kind}")

                t_ms = avg_time_ms(task, repeats=repeats)
                rows.append((name, kind, n, t_ms))
                print(f"{name:>9} | {kind:>13} | n={n:>6} | {t_ms:>10.3f} ms")
    return rows


def write_csv(path: Path, rows: List[Tuple[str, str, int, float]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["algorithm", "data_kind", "n", "time_ms"])
        w.writerows(rows)


def main() -> None:
    print(env_info())
    report_dir = Path(__file__).with_name("report")
    report_dir.mkdir(parents=True, exist_ok=True)

    sizes = [100, 200, 400, 800, 1200, 1600]
    kinds = ["random", "sorted", "reversed", "almost_sorted"]

    rows = run_benchmarks(sizes, kinds, repeats=5, seed=42)
    out_path = report_dir / "results.csv"
    write_csv(out_path, rows)
    print(f"\nSaved: {out_path}")


if __name__ == "__main__":
    main()
