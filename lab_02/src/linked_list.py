# linked_list.py
"""
Лабораторная работа 02: Связный список (LinkedList).

Файл содержит реализацию:
- Node
- LinkedList (head + tail)
"""

from __future__ import annotations  # O(1)

from dataclasses import dataclass  # O(1)
from typing import Any, Iterator, Optional, List  # O(1)


@dataclass
class Node:  # O(1)
    """Узел связного списка."""
    value: Any  # O(1)
    next: Optional["Node"] = None  # O(1)
    # Инициализация узла: O(1)


class LinkedList:
    """Односвязный список с указателями на head и tail."""

    def __init__(self) -> None:
        self.head: Optional[Node] = None  # O(1)
        self.tail: Optional[Node] = None  # O(1)
        self._size: int = 0  # O(1)
        # Итог: O(1)

    def __len__(self) -> int:
        return self._size  # O(1)
        # Итог: O(1)

    def is_empty(self) -> bool:
        return self._size == 0  # O(1)
        # Итог: O(1)

    def insert_at_start(self, value: Any) -> None:
        """Вставка в начало.

        Сложность: O(1)
        """
        new_node = Node(value, next=self.head)  # O(1)
        self.head = new_node  # O(1)
        if self.tail is None:  # O(1)
            self.tail = new_node  # O(1)
        self._size += 1  # O(1)
        # Итог: O(1)

    def insert_at_end(self, value: Any) -> None:
        """Вставка в конец.

        С tail-указателем: O(1)
        """
        new_node = Node(value)  # O(1)
        if self.tail is None:  # O(1)
            self.head = new_node  # O(1)
            self.tail = new_node  # O(1)
        else:
            self.tail.next = new_node  # O(1)
            self.tail = new_node  # O(1)
        self._size += 1  # O(1)
        # Итог: O(1)

    def delete_from_start(self) -> Any:
        """Удаление из начала.

        Сложность: O(1)
        """
        if self.head is None:  # O(1)
            raise IndexError("delete_from_start from empty LinkedList")  # O(1)

        removed = self.head  # O(1)
        self.head = removed.next  # O(1)
        if self.head is None:  # O(1)
            self.tail = None  # O(1)
        self._size -= 1  # O(1)
        return removed.value  # O(1)
        # Итог: O(1)

    def traversal(self) -> List[Any]:
        """Обход списка и возврат значений.

        Сложность: O(n)
        """
        values: List[Any] = []  # O(1)
        cur = self.head  # O(1)
        while cur is not None:  # O(n)
            values.append(cur.value)  # O(1)
            cur = cur.next  # O(1)
        return values  # O(1)
        # Итог: O(n)

    def __iter__(self) -> Iterator[Any]:
        cur = self.head  # O(1)
        while cur is not None:  # O(n)
            yield cur.value  # O(1)
            cur = cur.next  # O(1)
        # Итог: O(n)

    def __repr__(self) -> str:
        return f"LinkedList({self.traversal()})"  # traversal O(n)
        # Итог: O(n)
