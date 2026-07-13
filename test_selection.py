"""
test_selection.py
==================
Unit tests for Part 1 (deterministic_select, randomized_select).

Run with:  python3 -m pytest test_selection.py -v
       or:  python3 test_selection.py
"""

import random
import sys
import unittest

sys.path.insert(0, "../part1")
from selection import deterministic_select, randomized_select, median


class TestSelectionAlgorithms(unittest.TestCase):

    def _check_all_k(self, data, algo_name, algo_fn):
        expected_sorted = sorted(data)
        for k in range(1, len(data) + 1):
            with self.subTest(algo=algo_name, k=k, data=data):
                self.assertEqual(algo_fn(data, k), expected_sorted[k - 1])

    # ---- basic correctness on small arrays -------------------------------
    def test_small_random_array(self):
        data = [12, 3, 5, 7, 4, 19, 26, 3, 7, 1, 5]
        self._check_all_k(data, "deterministic", deterministic_select)
        self._check_all_k(data, "randomized", randomized_select)

    def test_single_element(self):
        self.assertEqual(deterministic_select([42], 1), 42)
        self.assertEqual(randomized_select([42], 1), 42)

    def test_two_elements(self):
        for data in ([1, 2], [2, 1]):
            self._check_all_k(data, "deterministic", deterministic_select)
            self._check_all_k(data, "randomized", randomized_select)

    # ---- duplicate-heavy arrays -------------------------------------------
    def test_all_duplicates(self):
        data = [7] * 20
        self._check_all_k(data, "deterministic", deterministic_select)
        self._check_all_k(data, "randomized", randomized_select)

    def test_many_duplicates(self):
        data = [1, 2, 2, 2, 3, 3, 4, 4, 4, 4, 5]
        self._check_all_k(data, "deterministic", deterministic_select)
        self._check_all_k(data, "randomized", randomized_select)

    # ---- already sorted / reverse sorted ----------------------------------
    def test_sorted_input(self):
        data = list(range(50))
        self._check_all_k(data, "deterministic", deterministic_select)
        self._check_all_k(data, "randomized", randomized_select)

    def test_reverse_sorted_input(self):
        data = list(range(50, 0, -1))
        self._check_all_k(data, "deterministic", deterministic_select)
        self._check_all_k(data, "randomized", randomized_select)

    # ---- negative numbers ---------------------------------------------------
    def test_negative_numbers(self):
        data = [-5, 3, -10, 0, 8, -1, 4, -7]
        self._check_all_k(data, "deterministic", deterministic_select)
        self._check_all_k(data, "randomized", randomized_select)

    # ---- larger randomized stress test -------------------------------------
    def test_large_random_arrays(self):
        random.seed(42)
        for _ in range(10):
            n = random.randint(50, 300)
            data = [random.randint(-1000, 1000) for _ in range(n)]
            k = random.randint(1, n)
            expected = sorted(data)[k - 1]
            self.assertEqual(deterministic_select(data, k), expected)
            self.assertEqual(randomized_select(data, k), expected)

    # ---- input is not mutated ----------------------------------------------
    def test_input_not_mutated(self):
        data = [5, 3, 8, 1, 9, 2]
        original = list(data)
        deterministic_select(data, 3)
        randomized_select(data, 3)
        self.assertEqual(data, original)

    # ---- out-of-range k raises ----------------------------------------------
    def test_invalid_k_raises(self):
        data = [1, 2, 3]
        with self.assertRaises(ValueError):
            deterministic_select(data, 0)
        with self.assertRaises(ValueError):
            deterministic_select(data, 4)
        with self.assertRaises(ValueError):
            randomized_select(data, 0)
        with self.assertRaises(ValueError):
            randomized_select(data, 4)

    # ---- median convenience function ----------------------------------------
    def test_median_odd_length(self):
        data = [5, 1, 4, 2, 3]
        self.assertEqual(median(data, "deterministic"), 3)
        self.assertEqual(median(data, "randomized"), 3)

    def test_median_even_length(self):
        data = [1, 2, 3, 4]
        self.assertEqual(median(data, "deterministic"), 2.5)
        self.assertEqual(median(data, "randomized"), 2.5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
