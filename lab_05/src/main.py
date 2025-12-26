from __future__ import annotations

"""ЛР-05: тесты -> эксперименты -> построение графиков."""

import subprocess
import sys


def main() -> None:
    print("Running unit tests...")
    subprocess.check_call([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"])

    print("\nRunning experiments...")
    subprocess.check_call([sys.executable, "experiment.py"])

    print("\nBuilding plots...")
    subprocess.check_call([sys.executable, "plot_results.py"])

    print("\nDone. See report/.")


if __name__ == "__main__":
    main()
