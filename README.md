# Assignment 6: Medians and Order Statistics & Elementary Data Structures

Monalisa S. Patil — MS in Computer Science, University of the Cumberlands
Course: Analysis of Algorithms

## Overview

This repository contains the implementation, tests, benchmarks, and report for
Assignment 6, covering:

- **Part 1** — Deterministic (Median-of-Medians) and Randomized (Quickselect)
  order-statistics selection algorithms.
- **Part 2** — Elementary data structures implemented from scratch: dynamic
  arrays, matrices, array-based stacks and queues, singly linked lists, and an
  optional rooted tree.

See **`Assignment_6_Report.docx`** for the full write-up: implementation
details, time/space complexity analysis, and empirical results with charts.

## Repository Structure

```
.
├── part1/
│   └── selection.py           # deterministic_select, randomized_select, median
├── part2/
│   ├── array_matrix.py        # DynamicArray, Matrix
│   ├── stack_queue.py         # ArrayStack, ArrayQueue (circular buffer)
│   ├── linked_list.py         # SinglyLinkedList
│   └── rooted_tree.py         # RootedTree (optional deliverable)
├── tests/
│   ├── test_selection.py            # Part 1 unit tests
│   ├── test_data_structures.py      # Part 2 unit tests
│   ├── benchmark_selection.py       # Part 1 empirical benchmark
│   ├── benchmark_data_structures.py # Part 2 empirical benchmark
│   ├── benchmark_results.csv        # Part 1 raw timing data
│   ├── benchmark_chart.png          # Part 1 chart (embedded in report)
│   ├── ds_benchmark_results.csv     # Part 2 raw timing data
│   └── ds_benchmark_chart.png       # Part 2 chart (embedded in report)
├── Assignment_6_Report.docx   # Full written report
└── README.md
```

## Requirements

- Python 3.9+
- `matplotlib` (only required to regenerate the benchmark charts):
  ```
  pip install matplotlib
  ```

No other third-party dependencies are used — all data structures and
algorithms are implemented from scratch using only the Python standard
library.

## How to Run

### Part 1 — Selection Algorithms

```bash
# Run the module directly for a quick demo
python3 part1/selection.py

# Run the unit test suite
cd tests
python3 test_selection.py -v          # or: python3 -m pytest test_selection.py -v

# Reproduce the empirical benchmark + charts
python3 benchmark_selection.py
```

### Part 2 — Data Structures

```bash
# Run each module directly for a quick demo
python3 part2/array_matrix.py
python3 part2/stack_queue.py
python3 part2/linked_list.py
python3 part2/rooted_tree.py

# Run the unit test suite
cd tests
python3 test_data_structures.py -v    # or: python3 -m pytest test_data_structures.py -v

# Reproduce the empirical benchmark + chart
python3 benchmark_data_structures.py
```

## Summary of Findings

**Part 1:** Both algorithms run in O(n) — Randomized Quickselect in expectation,
Median-of-Medians in the worst case, guaranteed by its group-of-5
median-of-medians pivot selection. Empirically, Quickselect is consistently
~3–5x faster in practice across random, sorted, reverse-sorted, and
duplicate-heavy inputs, because Median-of-Medians pays real constant-factor
overhead (grouping, per-group insertion sorts, extra recursion) on every call
in exchange for a worst-case guarantee that Quickselect cannot offer. Both
algorithms use a shared three-way partition, which keeps duplicate-heavy
inputs fast for both.

**Part 2:** Arrays give O(1) index-based access but O(n) front/middle
insertion and deletion; linked lists give O(1) front insertion/deletion but
O(n) index-based access. The benchmark in `benchmark_data_structures.py`
makes this concrete: n sequential front-insertions cost O(n²) total time on a
plain array versus O(n) total time on a linked list. This same trade-off
motivates implementing `ArrayQueue` as a circular buffer rather than a
naive shifting array, so that both enqueue and dequeue stay O(1) amortized.
Full details and a practical-applications table for each structure are in the
report.
