from __future__ import annotations

import random
import timeit
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

try:
    import matplotlib.pyplot as plt  # type: ignore
except Exception:  # pragma: no cover
    plt = None  # type: ignore

from greedy_algorithms import (
    Item,
    build_huffman_tree,
    fractional_knapsack,
    generate_huffman_codes,
    knapsack_01_dp,
)


def avg_time_ms(fn, repeats: int = 5) -> float:
    t = timeit.Timer(fn)
    runs = t.repeat(repeat=repeats, number=1)
    return (sum(runs) / repeats) * 1000.0


def random_freqs(k: int, seed: int = 42) -> Dict[str, int]:
    rng = random.Random(seed + k)
    return {chr(65 + i): rng.randint(1, 10_000) for i in range(k)}


def measure_huffman_times(sizes: List[int], repeats: int = 7) -> Tuple[List[int], List[float]]:
    times: List[float] = []
    for k in sizes:
        freqs = random_freqs(k)
        t_ms = avg_time_ms(lambda freqs=freqs: build_huffman_tree(freqs), repeats=repeats)
        times.append(t_ms)
    return sizes, times


def save_huffman_tree_plot(freqs: Dict[str, int], out_path: Path) -> None:
    """Simple Huffman tree visualization using matplotlib (no networkx)."""
    if plt is None:
        return

    root = build_huffman_tree(freqs)

    # Collect nodes with coordinates using in-order style layout.
    # x increases when visiting leaves.
    coords = {}
    labels = {}

    x_counter = 0

    def layout(node, depth: int = 0):
        nonlocal x_counter
        if node is None:
            return
        if node.left is None and node.right is None:
            x = x_counter
            x_counter += 1
            coords[id(node)] = (x, -depth)
        else:
            if node.left:
                layout(node.left, depth + 1)
            if node.right:
                layout(node.right, depth + 1)
            # place internal node in the middle of its children
            child_xs = []
            for child in (node.left, node.right):
                if child is not None and id(child) in coords:
                    child_xs.append(coords[id(child)][0])
            x = sum(child_xs) / len(child_xs) if child_xs else x_counter
            coords[id(node)] = (x, -depth)

        if node.symbol is not None:
            labels[id(node)] = f"{node.symbol}\n{node.freq}"
        else:
            labels[id(node)] = f"{node.freq}"

    layout(root)

    fig = plt.figure(figsize=(12, 6))
    ax = fig.add_subplot(111)

    # Draw edges
    def draw_edges(node):
        if node is None:
            return
        x0, y0 = coords[id(node)]
        for child, bit in ((node.left, "0"), (node.right, "1")):
            if child is None:
                continue
            x1, y1 = coords[id(child)]
            ax.plot([x0, x1], [y0, y1])
            ax.text((x0 + x1) / 2, (y0 + y1) / 2 + 0.1, bit, fontsize=8)
            draw_edges(child)

    draw_edges(root)

    # Draw nodes
    for node_id, (x, y) in coords.items():
        ax.scatter([x], [y])
        ax.text(x, y - 0.15, labels[node_id], ha="center", va="top", fontsize=8)

    ax.set_title("Huffman coding tree")
    ax.axis("off")
    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


def save_huffman_time_plot(sizes: List[int], times: List[float], out_path: Path) -> None:
    if plt is None:
        return
    fig = plt.figure(figsize=(10, 6))
    plt.plot(sizes, times, marker="o", label="Build Huffman tree")
    plt.xlabel("Number of unique symbols (k)")
    plt.ylabel("Time (ms)")
    plt.title("Huffman algorithm performance: time vs input size")
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.legend()
    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


def knapsack_greedy_vs_exact_demo() -> Tuple[float, float]:
    """Demonstrates that greedy doesn't solve 0/1 knapsack optimally."""
    # Small crafted example where ratio-based greedy can fail in 0/1.
    # weights must be integer for DP
    items = [Item(10, 60), Item(20, 100), Item(30, 120)]
    capacity = 50
    greedy_value, _ = fractional_knapsack(float(capacity), items)
    exact_value = knapsack_01_dp(capacity, items)
    return greedy_value, exact_value


def run_all(report_dir: Path | str = "report") -> None:
    report_path = Path(report_dir)
    report_path.mkdir(exist_ok=True)

    print("Running analysis...")

    # 1) Huffman time experiment
    sizes = [10, 20, 50, 100, 200, 400, 800]
    xs, times = measure_huffman_times(sizes)

    print("\nHuffman build time (ms):")
    for k, t in zip(xs, times):
        print(f"k={k:4d} -> {t:8.4f} ms")

    # 2) Plots
    save_huffman_time_plot(xs, times, report_path / "huffman_time.png")
    save_huffman_tree_plot(random_freqs(12), report_path / "huffman_tree.png")

    # 3) Greedy vs exact knapsack comparison
    greedy_val, exact_val = knapsack_greedy_vs_exact_demo()
    print("\nKnapsack comparison:")
    print(f"Fractional greedy value (upper bound): {greedy_val:.2f}")
    print(f"0/1 exact DP value:                   {exact_val:.2f}")
    if greedy_val != exact_val:
        print("Observation: fractional greedy differs from 0/1 optimum (as expected).")


if __name__ == "__main__":
    run_all()
