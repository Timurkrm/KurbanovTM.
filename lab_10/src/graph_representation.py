from __future__ import annotations
from dataclasses import dataclass
from typing import List, Iterable, Tuple


@dataclass
class Edge:
    to: int
    weight: float = 1.0


class GraphAdjList:
    def __init__(self, n: int, directed: bool = False):
        self.n = n
        self.directed = directed
        self.adj: List[List[Edge]] = [[] for _ in range(n)]

    def add_edge(self, u: int, v: int, w: float = 1.0):
        self.adj[u].append(Edge(v, w))
        if not self.directed:
            self.adj[v].append(Edge(u, w))

    def neighbors(self, u: int) -> Iterable[Edge]:
        return self.adj[u]


class GraphAdjMatrix:
    def __init__(self, n: int, directed: bool = False):
        self.n = n
        self.directed = directed
        self.mat: List[List[float | None]] = [[None]*n for _ in range(n)]

    def add_edge(self, u: int, v: int, w: float = 1.0):
        self.mat[u][v] = w
        if not self.directed:
            self.mat[v][u] = w

    def neighbors(self, u: int) -> Iterable[Tuple[int, float]]:
        for v, w in enumerate(self.mat[u]):
            if w is not None:
                yield v, w
