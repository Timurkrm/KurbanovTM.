from collections import deque
from graph_representation import GraphAdjList, GraphAdjMatrix


def bfs_list(graph: GraphAdjList, start: int):
    dist = [-1]*graph.n
    q = deque([start])
    dist[start] = 0
    while q:
        u = q.popleft()
        for e in graph.neighbors(u):
            if dist[e.to] == -1:
                dist[e.to] = dist[u] + 1
                q.append(e.to)
    return dist


def bfs_matrix(graph: GraphAdjMatrix, start: int):
    dist = [-1]*graph.n
    q = deque([start])
    dist[start] = 0
    while q:
        u = q.popleft()
        for v, _ in graph.neighbors(u):
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist
