from __future__ import annotations

"""Экспериментальное исследование (ЛР-05).

- Коэффициенты заполнения: 0.1, 0.5, 0.7, 0.9
- Операции: insert, search, delete
- Сравнение методов: chaining vs linear probing vs double hashing
- Влияние хеш-функции на коллизии
- Сохранение результатов в report/results.csv
"""

import csv
import random
import string
import timeit
from pathlib import Path
from typing import Callable, Dict, List, Tuple

from hash_functions import djb2_hash, polynomial_hash, simple_sum_hash
from hash_table_chaining import HashTableChaining
from hash_table_open_addressing import HashTableDoubleHashing, HashTableLinearProbing


HashFn = Callable[[str], int]


def make_keys(n: int, seed: int = 42, length: int = 12) -> List[str]:
    rnd = random.Random(seed)
    alphabet = string.ascii_letters + string.digits
    return ["".join(rnd.choice(alphabet) for _ in range(length)) for _ in range(n)]


def avg_time_ms(fn: Callable[[], None], repeats: int = 7, number: int = 1000) -> float:
    timer = timeit.Timer(fn)
    runs = timer.repeat(repeat=repeats, number=number)
    return (sum(runs) / repeats) * 1000.0 / number


def run_one_table(
    table_name: str,
    hash_name: str,
    hash_fn: HashFn,
    load_factors: List[float],
    capacity: int = 5000,
) -> List[Tuple[str, str, float, str, float, int]]:
    """Возвращает строки: (table, hash_fn, alpha, op, time_ms, collisions)."""
    rows: List[Tuple[str, str, float, str, float, int]] = []

    # запас ключей, чтобы хватило на заполнение + тестовые операции
    keys = make_keys(int(capacity * max(load_factors)) + 2000, seed=42)

    for alpha in load_factors:
        if table_name == "chaining":
            table = HashTableChaining(capacity=capacity, hash_fn=hash_fn)
        elif table_name == "linear":
            table = HashTableLinearProbing(capacity=capacity, hash_fn=hash_fn)
        elif table_name == "double":
            table = HashTableDoubleHashing(
                capacity=capacity,
                hash_fn=hash_fn,
                step_hash_fn=polynomial_hash,
            )
        else:
            raise ValueError("Unknown table name")

        target = max(1, int(table.capacity * alpha))
        used = keys[:target]
        for i, k in enumerate(used):
            table.insert(k, i)

        existing_key = used[len(used) // 2]
        missing_key = "___missing___" + existing_key
        new_key = keys[target + 1]

        # insert: вставляем один новый ключ
        t_insert = avg_time_ms(lambda: table.insert(new_key, 123), number=200, repeats=7)
        # search: для задания — измеряем поиск существующего ключа
        t_search = avg_time_ms(lambda: table.search(existing_key), number=2000, repeats=7)
        # delete: удаляем существующий ключ
        t_delete = avg_time_ms(lambda: table.delete(existing_key), number=200, repeats=7)

        collisions = getattr(table, "collisions", 0)
        rows.append((table_name, hash_name, alpha, "insert", t_insert, collisions))
        rows.append((table_name, hash_name, alpha, "search", t_search, collisions))
        rows.append((table_name, hash_name, alpha, "delete", t_delete, collisions))

    return rows


def main() -> None:
    report_dir = Path("report")
    report_dir.mkdir(exist_ok=True)

    load_factors = [0.1, 0.5, 0.7, 0.9]

    hash_fns: Dict[str, HashFn] = {
        "simple": simple_sum_hash,
        "polynomial": polynomial_hash,
        "djb2": djb2_hash,
    }

    all_rows: List[Tuple[str, str, float, str, float, int]] = []
    for table_name in ["chaining", "linear", "double"]:
        for hash_name, fn in hash_fns.items():
            all_rows.extend(run_one_table(table_name, hash_name, fn, load_factors))

    out_csv = report_dir / "results.csv"
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["table", "hash_fn", "alpha", "op", "time_ms", "collisions"])
        for r in all_rows:
            w.writerow([r[0], r[1], f"{r[2]:.1f}", r[3], f"{r[4]:.6f}", r[5]])

    print("Saved:", out_csv)


if __name__ == "__main__":
    main()
