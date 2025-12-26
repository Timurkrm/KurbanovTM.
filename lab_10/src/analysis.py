import random, timeit
from pathlib import Path
import matplotlib.pyplot as plt

from graph_representation import GraphAdjList, GraphAdjMatrix
from graph_traversal import bfs_list, bfs_matrix
from shortest_path import dijkstra_list, dijkstra_matrix


def avg_ms(fn):
    return sum(timeit.repeat(fn, repeat=3, number=1)) / 3 * 1000


def generate(n, m, weighted, seed):
    rnd = random.Random(seed)
    edges = []
    for i in range(1, n):
        u = rnd.randrange(i)
        w = rnd.randint(1, 20) if weighted else 1
        edges.append((u, i, w))
    while len(edges) < m:
        u, v = rnd.randrange(n), rnd.randrange(n)
        if u != v:
            w = rnd.randint(1, 20) if weighted else 1
            edges.append((u, v, w))
    gL = GraphAdjList(n)
    gM = GraphAdjMatrix(n)
    for u, v, w in edges:
        gL.add_edge(u, v, w)
        gM.add_edge(u, v, w)
    return gL, gM


def run():
    Path("report").mkdir(exist_ok=True)

    sizes = [200, 400, 600, 800]
    dl, dm = [], []
    for n in sizes:
        gL, gM = generate(n, 3*n, True, n)
        dl.append(avg_ms(lambda g=gL: dijkstra_list(g, 0)))
        dm.append(avg_ms(lambda g=gM: dijkstra_matrix(g, 0)))

    plt.figure()
    plt.plot(sizes, dl, label="Дейкстра (список)")
    plt.plot(sizes, dm, label="Дейкстра (матрица)")
    plt.xlabel("Число вершин")
    plt.ylabel("Время, мс")
    plt.title("Дейкстра: список vs матрица")
    plt.legend()
    plt.savefig("report/dijkstra_list_vs_matrix.png")
    plt.close()

    sizes = [500, 1000, 1500, 2000]
    bl, bm = [], []
    for n in sizes:
        gL, gM = generate(n, 3*n, False, n)
        bl.append(avg_ms(lambda g=gL: bfs_list(g, 0)))
        bm.append(avg_ms(lambda g=gM: bfs_matrix(g, 0)))

    plt.figure()
    plt.plot(sizes, bl, label="BFS (список)")
    plt.plot(sizes, bm, label="BFS (матрица)")
    plt.xlabel("Число вершин")
    plt.ylabel("Время, мс")
    plt.title("BFS: список vs матрица")
    plt.legend()
    plt.savefig("report/bfs_list_vs_matrix.png")
    plt.close()

    print("Построены 2 графика (list vs matrix).")
