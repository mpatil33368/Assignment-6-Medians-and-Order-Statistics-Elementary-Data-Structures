"""
benchmark_data_structures.py
==============================
Empirically compares array-based vs. linked-list-based front-insertion
cost, to make the O(n) vs O(1) trade-off from the report concrete.

Produces:
    - ds_benchmark_results.csv
    - ds_benchmark_chart.png
"""

import csv
import sys
import time

sys.path.insert(0, "../part2")
from array_matrix import DynamicArray
from linked_list import SinglyLinkedList

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SIZES = [500, 1000, 2000, 4000, 8000, 16000]


def time_front_inserts(structure_name: str, n: int) -> float:
    start = time.perf_counter()
    if structure_name == "array_insert_front":
        a = DynamicArray()
        for i in range(n):
            a.insert(0, i)   # worst case: always insert at index 0 -> O(n) shift each time
    elif structure_name == "linked_list_push_front":
        ll = SinglyLinkedList()
        for i in range(n):
            ll.push_front(i)  # O(1) each time
    else:
        raise ValueError(structure_name)
    return time.perf_counter() - start


def run_benchmark():
    rows = []
    for n in SIZES:
        arr_time = time_front_inserts("array_insert_front", n)
        ll_time = time_front_inserts("linked_list_push_front", n)
        rows.append({"n": n, "array_insert_front_sec": arr_time, "linked_list_push_front_sec": ll_time})
        print(f"n={n:6d}  array.insert(0,.)={arr_time:.6f}s  linked_list.push_front={ll_time:.6f}s")
    return rows


def write_csv(rows, path="ds_benchmark_results.csv"):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["n", "array_insert_front_sec", "linked_list_push_front_sec"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nWrote {path}")


def plot_results(rows, path="ds_benchmark_chart.png"):
    sizes = [r["n"] for r in rows]
    arr = [r["array_insert_front_sec"] for r in rows]
    ll = [r["linked_list_push_front_sec"] for r in rows]

    fig, ax = plt.subplots(figsize=(8, 5.5))
    ax.plot(sizes, arr, marker="o", label="Array: insert-at-front (O(n) each)", color="#c0392b")
    ax.plot(sizes, ll, marker="s", label="Linked list: push-front (O(1) each)", color="#2980b9")
    ax.set_xlabel("Number of insertions (n)")
    ax.set_ylabel("Total time (seconds)")
    ax.set_title("Front-Insertion Cost: Array vs. Linked List")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    print(f"Wrote {path}")


if __name__ == "__main__":
    results = run_benchmark()
    write_csv(results)
    plot_results(results)
