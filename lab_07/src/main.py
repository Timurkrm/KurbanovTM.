import subprocess
import sys


def main() -> None:
    # 1) tests
    subprocess.check_call([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"])

    # 2) experiments + plots
    from analysis import run_all

    run_all()


if __name__ == "__main__":
    main()
