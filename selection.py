"""
selection.py
=============

Part 1: Medians and Order Statistics

Implements two algorithms for finding the k-th smallest element of an
unsorted array (1-indexed k, i.e. k=1 returns the minimum):

    1. deterministic_select   -- Median-of-Medians (worst-case O(n))
    2. randomized_select      -- Randomized Quickselect (expected O(n))

Both operate in place on a *copy* of the input list so the caller's data
is never mutated, and both handle duplicate elements correctly by using
a three-way (Dutch national flag) partition.

Author: Monalisa S. Patil
Course: MSCS - Analysis of Algorithms - University of the Cumberlands
"""

from __future__ import annotations

import random
from typing import List, Sequence, Tuple


# --------------------------------------------------------------------------- #
# Shared helpers
# --------------------------------------------------------------------------- #

def _three_way_partition(arr: List[int], low: int, high: int, pivot_value: int) -> Tuple[int, int]:
    """
    Partitions arr[low..high] around pivot_value into three regions:
        [low, lt)      : elements < pivot_value
        [lt, gt]       : elements == pivot_value
        (gt, high]     : elements > pivot_value

    Returns the tuple (lt, gt) delimiting the "equal to pivot" band.
    This is the classic Dutch National Flag partition and is what lets
    both selection algorithms handle heavy duplicate loads in O(n) per
    partition step instead of degrading on arrays of equal elements.
    """
    lt, i, gt = low, low, high
    while i <= gt:
        if arr[i] < pivot_value:
            arr[lt], arr[i] = arr[i], arr[lt]
            lt += 1
            i += 1
        elif arr[i] > pivot_value:
            arr[i], arr[gt] = arr[gt], arr[i]
            gt -= 1
        else:
            i += 1
    return lt, gt


# --------------------------------------------------------------------------- #
# 1. Randomized Quickselect  (expected O(n))
# --------------------------------------------------------------------------- #

def randomized_select(data: Sequence[int], k: int) -> int:
    """
    Returns the k-th smallest element (1-indexed) of `data` using
    Randomized Quickselect.

    Expected running time: O(n)
    Worst-case running time: O(n^2)  (astronomically unlikely with random pivots)
    Extra space: O(1) beyond the input copy (in-place, iterative-style recursion)
    """
    if not (1 <= k <= len(data)):
        raise ValueError(f"k={k} is out of bounds for array of length {len(data)}")

    arr = list(data)
    return _randomized_select(arr, 0, len(arr) - 1, k - 1)


def _randomized_select(arr: List[int], low: int, high: int, i: int) -> int:
    """Recursively finds the element that would sit at index i if arr[low..high] were sorted."""
    while True:
        if low == high:
            return arr[low]

        pivot_index = random.randint(low, high)
        pivot_value = arr[pivot_index]
        lt, gt = _three_way_partition(arr, low, high, pivot_value)

        if lt <= i <= gt:
            return arr[i]
        elif i < lt:
            high = lt - 1
        else:
            low = gt + 1


# --------------------------------------------------------------------------- #
# 2. Deterministic Median-of-Medians Select  (worst-case O(n))
# --------------------------------------------------------------------------- #

_GROUP_SIZE = 5  # Groups of 5 are what make the recurrence solve to O(n).


def deterministic_select(data: Sequence[int], k: int) -> int:
    """
    Returns the k-th smallest element (1-indexed) of `data` using the
    Median-of-Medians (BFPRT) selection algorithm.

    Worst-case running time: O(n)
    Extra space: O(n) auxiliary (recursion stack + medians array)
    """
    if not (1 <= k <= len(data)):
        raise ValueError(f"k={k} is out of bounds for array of length {len(data)}")

    arr = list(data)
    return _deterministic_select(arr, 0, len(arr) - 1, k - 1)


def _deterministic_select(arr: List[int], low: int, high: int, i: int) -> int:
    while True:
        if low == high:
            return arr[low]

        pivot_value = _median_of_medians(arr, low, high)
        lt, gt = _three_way_partition(arr, low, high, pivot_value)

        if lt <= i <= gt:
            return arr[i]
        elif i < lt:
            high = lt - 1
        else:
            low = gt + 1


def _median_of_medians(arr: List[int], low: int, high: int) -> int:
    """
    Splits arr[low..high] into groups of 5, finds the median of each group
    by insertion sort (cheap for n=5), then recursively finds the median
    of those group-medians. This "median of medians" is guaranteed to be
    >= at least 30% and <= at least 30% of the elements, which bounds the
    worst-case partition split and yields the O(n) recurrence
    T(n) <= T(n/5) + T(7n/10) + O(n).
    """
    n = high - low + 1
    num_groups = (n + _GROUP_SIZE - 1) // _GROUP_SIZE
    medians = [0] * num_groups

    for g in range(num_groups):
        group_low = low + g * _GROUP_SIZE
        group_high = min(group_low + _GROUP_SIZE - 1, high)
        medians[g] = _insertion_sort_median(arr, group_low, group_high)

    if num_groups == 1:
        return medians[0]

    # Recursively select the median of the medians array (its own k-th element).
    return _deterministic_select(medians, 0, num_groups - 1, (num_groups - 1) // 2)


def _insertion_sort_median(arr: List[int], low: int, high: int) -> int:
    """Insertion-sorts the small slice arr[low..high] in place and returns its median value."""
    for i in range(low + 1, high + 1):
        key = arr[i]
        j = i - 1
        while j >= low and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    mid = low + (high - low) // 2
    return arr[mid]


# --------------------------------------------------------------------------- #
# Convenience wrapper
# --------------------------------------------------------------------------- #

def median(data: Sequence[int], algorithm: str = "randomized") -> float:
    """
    Returns the median of `data` using the requested selection algorithm.
    For even-length arrays, averages the two middle order statistics.
    """
    n = len(data)
    select_fn = randomized_select if algorithm == "randomized" else deterministic_select

    if n % 2 == 1:
        return select_fn(data, n // 2 + 1)
    lower = select_fn(data, n // 2)
    upper = select_fn(data, n // 2 + 1)
    return (lower + upper) / 2


if __name__ == "__main__":
    sample = [12, 3, 5, 7, 4, 19, 26, 3, 7, 1, 5]
    sorted_sample = sorted(sample)
    print("Sample:", sample)
    print("Sorted:", sorted_sample)
    for k in range(1, len(sample) + 1):
        rs = randomized_select(sample, k)
        ds = deterministic_select(sample, k)
        print(f"k={k:2d}  expected={sorted_sample[k-1]:3d}  randomized={rs:3d}  deterministic={ds:3d}")
