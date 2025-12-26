from __future__ import annotations

"""Лабораторная 04: точка входа (замеры + графики)."""

import subprocess
import sys


def main() -> None:
    print("Lab-04: running benchmarks...")
    subprocess.check_call([sys.executable, "performance_test.py"])

    print("\nLab-04: plotting results...")
    subprocess.check_call([sys.executable, "plot_results.py"])

    print("\nГотово. Результаты в папке report/.")


if __name__ == "__main__":
    main()
