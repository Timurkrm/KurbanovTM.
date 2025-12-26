from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> None:
    # 1) run unit tests
    print("Running unit tests...")
    subprocess.check_call([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"])

    # 2) run analysis + plots
    print("\nRunning analysis and building plots...")
    subprocess.check_call([sys.executable, "analysis.py"])


if __name__ == "__main__":
    # Ensure report dir exists even if analysis is modified
    Path("report").mkdir(exist_ok=True)
    main()
