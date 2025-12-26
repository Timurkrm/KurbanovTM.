from __future__ import annotations
from typing import List, Optional, Sequence, Tuple


def binary_search_recursive(arr: Sequence[int], target: int, left: int = 0, right: Optional[int] = None) -> int:
    if right is None:
        right = len(arr) - 1
    if left > right:
        return -1
    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    if arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    return binary_search_recursive(arr, target, left, mid - 1)


def hanoi_moves(n: int, source: str = "A", target: str = "C", auxiliary: str = "B") -> List[Tuple[str, str]]:
    if n < 0:
        raise ValueError("n must be >= 0")
    moves: List[Tuple[str, str]] = []

    def solve(k: int, s: str, t: str, a: str) -> None:
        if k == 0:
            return
        solve(k - 1, s, a, t)
        moves.append((s, t))
        solve(k - 1, a, t, s)

    solve(n, source, target, auxiliary)
    return moves
