"""
array_matrix.py
================
Part 2: Elementary Data Structures - Arrays and Matrices

A minimal, from-scratch dynamic Array (mimicking the amortized-doubling
behavior of Python's own list / C++'s std::vector) and a row-major Matrix
built on top of it. Implemented without using Python's built-in list as
a shortcut for the core storage semantics -- we manage a fixed-capacity
backing buffer manually and grow it ourselves so the amortized-O(1)
append behavior is genuinely implemented, not borrowed.
"""

from __future__ import annotations
from typing import Any, Iterator, List


class DynamicArray:
    """
    A resizable array with amortized O(1) append, implemented with an
    explicit capacity/size split over a fixed-size backing buffer.
    """

    def __init__(self, initial_capacity: int = 4):
        self._capacity = max(1, initial_capacity)
        self._size = 0
        self._buffer: List[Any] = [None] * self._capacity

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[Any]:
        for i in range(self._size):
            yield self._buffer[i]

    def __repr__(self) -> str:
        return f"DynamicArray({[self._buffer[i] for i in range(self._size)]})"

    def _resize(self, new_capacity: int) -> None:
        new_buffer = [None] * new_capacity
        for i in range(self._size):
            new_buffer[i] = self._buffer[i]
        self._buffer = new_buffer
        self._capacity = new_capacity

    # ---- core operations ---------------------------------------------------

    def get(self, index: int) -> Any:
        """O(1) random access."""
        self._check_index(index)
        return self._buffer[index]

    def set(self, index: int, value: Any) -> None:
        """O(1) in-place update."""
        self._check_index(index)
        self._buffer[index] = value

    def append(self, value: Any) -> None:
        """Amortized O(1): doubles capacity when the buffer fills."""
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        self._buffer[self._size] = value
        self._size += 1

    def insert(self, index: int, value: Any) -> None:
        """O(n): shifts all elements from `index` onward one slot right."""
        if not (0 <= index <= self._size):
            raise IndexError(f"insert index {index} out of range")
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        for i in range(self._size, index, -1):
            self._buffer[i] = self._buffer[i - 1]
        self._buffer[index] = value
        self._size += 1

    def delete(self, index: int) -> Any:
        """O(n): shifts all elements after `index` one slot left."""
        self._check_index(index)
        removed = self._buffer[index]
        for i in range(index, self._size - 1):
            self._buffer[i] = self._buffer[i + 1]
        self._buffer[self._size - 1] = None
        self._size -= 1
        # Shrink to avoid unbounded wasted space once usage drops below 25%.
        if 0 < self._size <= self._capacity // 4:
            self._resize(max(1, self._capacity // 2))
        return removed

    def _check_index(self, index: int) -> None:
        if not (0 <= index < self._size):
            raise IndexError(f"index {index} out of range for size {self._size}")


class Matrix:
    """
    A 2D matrix backed by a single row-major DynamicArray of rows,
    each of which is itself a DynamicArray. Supports basic access,
    insertion/deletion of rows, and elementwise operations.
    """

    def __init__(self, rows: int, cols: int, fill: Any = 0):
        self.rows = rows
        self.cols = cols
        self._data = DynamicArray(initial_capacity=max(1, rows))
        for _ in range(rows):
            row = DynamicArray(initial_capacity=max(1, cols))
            for _ in range(cols):
                row.append(fill)
            self._data.append(row)

    def get(self, r: int, c: int) -> Any:
        return self._data.get(r).get(c)

    def set(self, r: int, c: int, value: Any) -> None:
        self._data.get(r).set(c, value)

    def insert_row(self, index: int, values: List[Any]) -> None:
        if len(values) != self.cols:
            raise ValueError(f"row must have {self.cols} columns")
        row = DynamicArray(initial_capacity=max(1, self.cols))
        for v in values:
            row.append(v)
        self._data.insert(index, row)
        self.rows += 1

    def delete_row(self, index: int) -> List[Any]:
        removed = self._data.delete(index)
        self.rows -= 1
        return list(removed)

    def add(self, other: "Matrix") -> "Matrix":
        """Elementwise matrix addition, O(rows * cols)."""
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("matrix dimensions must match for addition")
        result = Matrix(self.rows, self.cols)
        for r in range(self.rows):
            for c in range(self.cols):
                result.set(r, c, self.get(r, c) + other.get(r, c))
        return result

    def multiply(self, other: "Matrix") -> "Matrix":
        """Standard O(n^3) matrix multiplication."""
        if self.cols != other.rows:
            raise ValueError("inner matrix dimensions must match for multiplication")
        result = Matrix(self.rows, other.cols)
        for i in range(self.rows):
            for j in range(other.cols):
                total = 0
                for k in range(self.cols):
                    total += self.get(i, k) * other.get(k, j)
                result.set(i, j, total)
        return result

    def to_list(self) -> List[List[Any]]:
        return [[self.get(r, c) for c in range(self.cols)] for r in range(self.rows)]

    def __repr__(self) -> str:
        return "\n".join(str(row) for row in self.to_list())


if __name__ == "__main__":
    arr = DynamicArray()
    for v in [10, 20, 30]:
        arr.append(v)
    arr.insert(1, 15)
    print("Array after inserts:", list(arr))
    arr.delete(0)
    print("Array after delete: ", list(arr))

    m1 = Matrix(2, 2, fill=0)
    m1.set(0, 0, 1); m1.set(0, 1, 2); m1.set(1, 0, 3); m1.set(1, 1, 4)
    m2 = Matrix(2, 2, fill=0)
    m2.set(0, 0, 5); m2.set(0, 1, 6); m2.set(1, 0, 7); m2.set(1, 1, 8)
    print("\nMatrix 1:\n", m1)
    print("\nMatrix 2:\n", m2)
    print("\nSum:\n", m1.add(m2))
    print("\nProduct:\n", m1.multiply(m2))
