import random
import timeit
import matplotlib.pyplot as plt

from binary_search_tree import BinarySearchTree


def measure_search_time(tree, values):
    return timeit.timeit(lambda: [tree.search(v) for v in values], number=1)


def run_analysis():
    sizes = [100, 500, 1000, 2000, 5000]
    balanced_times = []
    degenerate_times = []

    for n in sizes:
        values = list(range(n))
        random.shuffle(values)

        balanced = BinarySearchTree()
        for v in values:
            balanced.insert(v)

        degenerate = BinarySearchTree()
        for v in sorted(values):
            degenerate.insert(v)

        search_values = random.sample(values, min(100, n))

        balanced_times.append(measure_search_time(balanced, search_values))
        degenerate_times.append(measure_search_time(degenerate, search_values))

    plt.plot(sizes, balanced_times, label="Balanced BST")
    plt.plot(sizes, degenerate_times, label="Degenerate BST")
    plt.xlabel("Количество элементов")
    plt.ylabel("Время поиска")
    plt.title("Сравнение времени поиска в BST")
    plt.legend()
    plt.grid(True)
    plt.savefig("report/search_time_comparison.png")
    plt.close()
