# task_solutions.py
"""
Лабораторная работа 02: Практические задачи со структурами данных.

Задачи:
1) Проверка сбалансированности скобок (stack на list)
2) Симуляция очереди печати (queue на deque)
3) Проверка палиндрома (deque)

Запуск для демонстрации:
    python task_solutions.py
"""

from __future__ import annotations  # O(1)

from collections import deque  # O(1)
from dataclasses import dataclass  # O(1)
from typing import Deque, List, Optional, Tuple  # O(1)


# ---------------------- 1) Сбалансированность скобок ----------------------

def is_brackets_balanced(s: str) -> bool:
    """Проверяет баланс скобок (), [], {}.

    Используется стек на list.
    Сложность: O(n)
    """
    pairs = {")": "(", "]": "[", "}": "{"}  # O(1)
    stack: List[str] = []  # O(1)

    for ch in s:  # O(n)
        if ch in "([{":  # O(1)
            stack.append(ch)  # O(1)
        elif ch in ")]}":  # O(1)
            if not stack:  # O(1)
                return False  # O(1)
            top = stack.pop()  # O(1)
            if top != pairs[ch]:  # O(1)
                return False  # O(1)

    return len(stack) == 0  # O(1)
    # Итог: O(n)


# ---------------------- 2) Очередь печати ----------------------

@dataclass(frozen=True)
class PrintJob:  # O(1)
    name: str  # O(1)
    pages: int  # O(1)


def simulate_print_queue(jobs: List[PrintJob]) -> List[str]:
    """Симуляция обработки задач печати.

    Очередь реализована через deque.
    Сложность: O(k), где k — число задач.
    """
    q: Deque[PrintJob] = deque(jobs)  # O(k)
    log: List[str] = []  # O(1)

    while q:  # O(k)
        job = q.popleft()  # O(1)
        log.append(f"Printed: {job.name} ({job.pages} pages)")  # O(1)

    return log  # O(1)
    # Итог: O(k)


# ---------------------- 3) Палиндром ----------------------

def is_palindrome(seq: str) -> bool:
    """Проверка палиндрома с помощью deque.

    Сложность: O(n)
    """
    d: Deque[str] = deque(ch.lower() for ch in seq if ch.isalnum())  # O(n)

    while len(d) > 1:  # O(n)
        if d.popleft() != d.pop():  # O(1)
            return False  # O(1)

    return True  # O(1)
    # Итог: O(n)


def _demo() -> None:
    print("== Brackets ==")
    tests = ["{[()]}", "{[(])}", "(()[])", "([)]", "", "((("]
    for t in tests:
        print(f"{t!r} -> {is_brackets_balanced(t)}")

    print("\n== Print queue ==")
    jobs = [PrintJob("doc1.pdf", 3), PrintJob("photo.png", 1), PrintJob("report.docx", 10)]
    for line in simulate_print_queue(jobs):
        print(line)

    print("\n== Palindrome ==")
    pal_tests = ["ABBA", "A man, a plan, a canal: Panama", "Hello", "1221", "12 21"]
    for t in pal_tests:
        print(f"{t!r} -> {is_palindrome(t)}")


if __name__ == "__main__":
    _demo()
