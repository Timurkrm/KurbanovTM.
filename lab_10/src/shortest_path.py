import heapq
from graph_representation import GraphAdjList, GraphAdjMatrix


def dijkstra_list(graph: GraphAdjList, start: int):
    INF = float("inf")
    dist = [INF]*graph.n
    dist[start] = 0
    pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue
        for e in graph.neighbors(u):
            nd = d + e.weight
            if nd < dist[e.to]:
                dist[e.to] = nd
                heapq.heappush(pq, (nd, e.to))
    return dist


def dijkstra_matrix(graph: GraphAdjMatrix, start: int):
    INF = float("inf")
    n = graph.n
    dist = [INF]*n
    used = [False]*n
    dist[start] = 0
    for _ in range(n):
        v = -1
        for i in range(n):
            if not used[i] and (v == -1 or dist[i] < dist[v]):
                v = i
        if dist[v] == INF:
            break
        used[v] = True
        for to, w in graph.neighbors(v):
            if dist[v] + w < dist[to]:
                dist[to] = dist[v] + w
    return dist
