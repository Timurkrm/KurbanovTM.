from __future__ import annotations

from dataclasses import dataclass
from heapq import heappop, heappush
from typing import Dict, Iterable, List, Optional, Sequence, Tuple


# =========================
# Interval Scheduling
# =========================
# Average/worst complexity: sorting O(n log n), then linear scan O(n) => O(n log n)
Interval = Tuple[int, int]


def interval_scheduling(intervals: Sequence[Interval]) -> List[Interval]:
    """Selects a maximum-size set of non-overlapping intervals.

    Greedy choice: pick the interval with the earliest finish time,
    then continue with intervals starting after the last chosen finish.

    Args:
        intervals: sequence of (start, end) with start <= end.

    Returns:
        List of chosen intervals (in the order they are selected).
    """
    normalized = [(s, e) for s, e in intervals]
    normalized.sort(key=lambda x: x[1])  # by end time

    chosen: List[Interval] = []
    current_end: Optional[int] = None

    for s, e in normalized:
        if current_end is None or s >= current_end:
            chosen.append((s, e))
            current_end = e

    return chosen


# =========================
# Fractional Knapsack
# =========================
# Complexity: sorting O(n log n), one pass O(n) => O(n log n)
@dataclass(frozen=True)
class Item:
    weight: float
    value: float

    @property
    def ratio(self) -> float:
        if self.weight <= 0:
            raise ValueError("Item weight must be > 0")
        return self.value / self.weight


@dataclass(frozen=True)
class TakenItem:
    item: Item
    fraction: float  # [0, 1]


def fractional_knapsack(capacity: float, items: Sequence[Item]) -> Tuple[float, List[TakenItem]]:
    """Maximizes value for *fractional* knapsack (continuous version).

    Greedy choice: take items by decreasing value/weight ratio.

    Returns:
        total_value, list of (item, fraction) taken
    """
    if capacity < 0:
        raise ValueError("capacity must be >= 0")

    items_sorted = sorted(items, key=lambda it: it.ratio, reverse=True)

    total_value = 0.0
    remaining = capacity
    taken: List[TakenItem] = []

    for it in items_sorted:
        if remaining <= 0:
            break
        if it.weight <= remaining:
            total_value += it.value
            remaining -= it.weight
            taken.append(TakenItem(it, 1.0))
        else:
            frac = remaining / it.weight
            total_value += it.value * frac
            taken.append(TakenItem(it, frac))
            remaining = 0.0

    return total_value, taken


# Exact 0/1 knapsack for comparison (DP). Complexity: O(n * capacity_int)
def knapsack_01_dp(capacity: int, items: Sequence[Item]) -> float:
    """Exact DP solution for 0/1 knapsack (small capacities)."""
    if capacity < 0:
        raise ValueError("capacity must be >= 0")

    # DP over integer capacity
    dp = [0.0] * (capacity + 1)
    for it in items:
        w = int(it.weight)
        v = it.value
        if w <= 0:
            raise ValueError("For 0/1 DP, weights must be positive integers")
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]


# =========================
# Coin Change (Greedy)
# =========================
# Complexity: O(k + m) where k=#denoms, m=#coins taken (<= amount/min_denom)
def coin_change_greedy(amount: int, denominations: Sequence[int]) -> Dict[int, int]:
    """Greedy coin change for canonical systems (e.g., standard currency).

    Args:
        amount: amount to make.
        denominations: coin values (positive ints). Recommended: sorted descending.

    Returns:
        Dict coin -> count.
    """
    if amount < 0:
        raise ValueError("amount must be >= 0")
    if not denominations:
        raise ValueError("denominations must be non-empty")
    if any(d <= 0 for d in denominations):
        raise ValueError("all denominations must be > 0")

    denoms = sorted(denominations, reverse=True)
    remaining = amount
    result: Dict[int, int] = {}

    for d in denoms:
        if remaining <= 0:
            break
        cnt, remaining = divmod(remaining, d)
        if cnt:
            result[d] = cnt

    if remaining != 0:
        # Greedy couldn't represent amount with given denominations
        raise ValueError("amount cannot be represented by given denominations")

    return result


# =========================
# Huffman Coding
# =========================
# Complexity: O(k log k) where k=#symbols (heap operations)
@dataclass
class HuffmanNode:
    freq: int
    symbol: Optional[str] = None
    left: Optional["HuffmanNode"] = None
    right: Optional["HuffmanNode"] = None

    # for heapq (tie-breaker by symbol presence)
    def __lt__(self, other: "HuffmanNode") -> bool:
        if self.freq != other.freq:
            return self.freq < other.freq
        # deterministic tie-breaker
        s1 = self.symbol if self.symbol is not None else ""
        s2 = other.symbol if other.symbol is not None else ""
        return s1 < s2


def build_huffman_tree(freqs: Dict[str, int]) -> HuffmanNode:
    """Builds Huffman tree from a frequency dictionary.

    Args:
        freqs: mapping symbol -> positive frequency

    Returns:
        Root HuffmanNode.
    """
    if not freqs:
        raise ValueError("freqs must be non-empty")
    if any(v <= 0 for v in freqs.values()):
        raise ValueError("all frequencies must be > 0")

    heap: List[HuffmanNode] = []
    for sym, fr in freqs.items():
        heappush(heap, HuffmanNode(freq=fr, symbol=sym))

    # Special case: single symbol
    if len(heap) == 1:
        only = heappop(heap)
        # Create a dummy parent so that the symbol gets a code (e.g., "0")
        return HuffmanNode(freq=only.freq, left=only)

    while len(heap) > 1:
        a = heappop(heap)
        b = heappop(heap)
        parent = HuffmanNode(freq=a.freq + b.freq, left=a, right=b)
        heappush(heap, parent)

    return heappop(heap)


def generate_huffman_codes(root: HuffmanNode) -> Dict[str, str]:
    """Generates Huffman codes from the tree root."""
    codes: Dict[str, str] = {}

    def dfs(node: Optional[HuffmanNode], prefix: str) -> None:
        if node is None:
            return
        if node.symbol is not None:
            codes[node.symbol] = prefix or "0"
            return
        dfs(node.left, prefix + "0")
        dfs(node.right, prefix + "1")

    dfs(root, "")
    return codes


def huffman_encode(text: str, codes: Dict[str, str]) -> str:
    """Encodes text using precomputed codes."""
    return "".join(codes[ch] for ch in text)


def huffman_decode(encoded_bits: str, root: HuffmanNode) -> str:
    """Decodes bitstring using Huffman tree."""
    out: List[str] = []
    node = root

    for bit in encoded_bits:
        node = node.left if bit == "0" else node.right  # type: ignore[assignment]
        if node is None:
            raise ValueError("Invalid encoding for provided tree")
        if node.symbol is not None:
            out.append(node.symbol)
            node = root

    return "".join(out)


# =========================
# MST (Kruskal) - optional
# =========================
# Complexity: sort edges O(E log E), DSU near O(E α(V))
Edge = Tuple[int, int, float]  # (u, v, weight)


class DisjointSet:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


def kruskal_mst(num_vertices: int, edges: Sequence[Edge]) -> Tuple[float, List[Edge]]:
    """Returns total weight and list of edges in MST (or forest if disconnected)."""
    if num_vertices <= 0:
        raise ValueError("num_vertices must be > 0")
    dsu = DisjointSet(num_vertices)
    mst: List[Edge] = []
    total = 0.0

    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if dsu.union(u, v):
            mst.append((u, v, w))
            total += w
            if len(mst) == num_vertices - 1:
                break
    return total, mst
