from recursion import factorial, fibonacci_naive, power_fast
from memoization import fibonacci_memoized
import memoization


def main() -> None:
    print("Лабораторная работа 03 — Рекурсия")
    print("--------------------------------")

    print("5! =", factorial(5))
    print("fib naive(10) =", fibonacci_naive(10))
    print("fib memo(10) =", fibonacci_memoized(10, cache={}))
    print("2^10 =", power_fast(2, 10))

    print("\nПостроение графика Fibonacci...")
    memoization.main()


if __name__ == "__main__":
    main()
