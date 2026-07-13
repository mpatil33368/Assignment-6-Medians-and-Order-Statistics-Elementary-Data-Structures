"""
benchmark_selection.py
=======================
Empirically compares deterministic_select (Median-of-Medians) against
randomized_select (Randomized Quickselect) across several input sizes
and distributions, and increases Python's recursion limit to
accommodate the deterministic algorithm's deeper recursion tree on
adversarial (sorted / reverse-sorted) inputs.

Produces:
    - benchmark_results.csv   (raw timing data)
    - benchmark_chart.png     (time vs. input size, one line per algorithm/distribution)

Run with:  python3 benchmark_selection.py
"""

import csv
import random
import sys
import time

sys.setrecursionlimit(20000)
sys.path.insert(0, "../part1")
from selection import deterministic_select, randomized_select

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


SIZES = [100, 500, 1000, 2500, 5000, 10000, 20000]
DISTRIBUTIONS = ["random", "sorted", "reverse_sorted", "many_duplicates"]
TRIALS_PER_CONFIG = 5


def make_data(n: int, distribution: str) -> list:
    if distribution == "random":
        return [random.randint(-n, n) for _ in range(n)]
    if distribution == "sorted":
        return list(range(n))
    if distribution == "reverse_sorted":
        return list(range(n, 0, -1))
    if distribution == "many_duplicates":
        # Only ~ sqrt(n) distinct values -> heavy duplicate load
        distinct = max(2, int(n ** 0.5))
        return [random.randint(0, distinct) for _ in range(n)]
    raise ValueError(distribution)


def time_call(fn, data, k, trials=TRIALS_PER_CONFIG) -> float:
    best = float("inf")
    for _ in range(trials):
        start = time.perf_counter()
        fn(data, k)
        elapsed = time.perf_counter() - start
        best = min(best, elapsed)
    return best


def run_benchmark():
    random.seed(7)
    rows = []
    for distribution in DISTRIBUTIONS:
        for n in SIZES:
            data = make_data(n, distribution)
            k = n // 2  # median-ish query for every configuration

            det_time = time_call(deterministic_select, data, k)
            rand_time = time_call(randomized_select, data, k)

            rows.append({
                "distribution": distribution,
                "n": n,
                "deterministic_sec": det_time,
                "randomized_sec": rand_time,
            })
            print(f"{distribution:16s} n={n:6d}  deterministic={det_time:.6f}s  randomized={rand_time:.6f}s")
    return rows


def write_csv(rows, path="benchmark_results.csv"):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["distribution", "n", "deterministic_sec", "randomized_sec"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nWrote {path}")


def plot_results(rows, path="benchmark_chart.png"):
    fig, axes = plt.subplots(2, 2, figsize=(13, 9))
    axes = axes.flatten()

    for ax, distribution in zip(axes, DISTRIBUTIONS):
        subset = [r for r in rows if r["distribution"] == distribution]
        sizes = [r["n"] for r in subset]
        det = [r["deterministic_sec"] for r in subset]
        rnd = [r["randomized_sec"] for r in subset]

        ax.plot(sizes, det, marker="o", label="Deterministic (Median-of-Medians)", color="#c0392b")
        ax.plot(sizes, rnd, marker="s", label="Randomized (Quickselect)", color="#2980b9")
        ax.set_title(distribution.replace("_", " ").title())
        ax.set_xlabel("Input size (n)")
        ax.set_ylabel("Time (seconds, best of trials)")
        ax.legend(fontsize=8)
        ax.grid(alpha=0.3)

    fig.suptitle("Selection Algorithm Runtime: Deterministic vs. Randomized", fontsize=14)
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(path, dpi=150)
    print(f"Wrote {path}")


if __name__ == "__main__":
    results = run_benchmark()
    write_csv(results)
    plot_results(results)
