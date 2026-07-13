"""
stack_queue.py
==============
Part 2: Elementary Data Structures - Stacks and Queues (array-based)

Both structures are built directly on top of DynamicArray (see
array_matrix.py) so their internal storage is our own resizable-array
implementation rather than Python's native list.

Stack: LIFO, backed directly by DynamicArray (push/pop at the end -> O(1) amortized).

Queue: FIFO, implemented as a *circular buffer* over a fixed-size Python
list that we grow manually. A naive array-based queue that always pops
from the front is O(n) per dequeue (everything shifts); the circular
buffer avoids that by tracking head/tail indices modulo capacity, giving
O(1) amortized enqueue and dequeue.
"""

from __future__ import annotations
from typing import Any, List

from array_matrix import DynamicArray


class ArrayStack:
    """LIFO stack backed by a DynamicArray."""

    def __init__(self):
        self._data = DynamicArray()

    def __len__(self) -> int:
        return len(self._data)

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def push(self, value: Any) -> None:
        """Amortized O(1)."""
        self._data.append(value)

    def pop(self) -> Any:
        """O(1): removes and returns the top element."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._data.delete(len(self._data) - 1)

    def peek(self) -> Any:
        """O(1): returns (without removing) the top element."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._data.get(len(self._data) - 1)

    def __repr__(self) -> str:
        return f"ArrayStack({list(self._data)})  <- top"


class ArrayQueue:
    """
    FIFO queue implemented as a circular buffer to guarantee O(1)
    amortized enqueue/dequeue (a plain shift-on-dequeue array queue
    would cost O(n) per dequeue).
    """

    def __init__(self, initial_capacity: int = 4):
        self._capacity = max(1, initial_capacity)
        self._buffer: List[Any] = [None] * self._capacity
        self._head = 0      # index of the front element
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def _resize(self, new_capacity: int) -> None:
        new_buffer = [None] * new_capacity
        for i in range(self._size):
            new_buffer[i] = self._buffer[(self._head + i) % self._capacity]
        self._buffer = new_buffer
        self._capacity = new_capacity
        self._head = 0

    def enqueue(self, value: Any) -> None:
        """Amortized O(1): adds to the back of the queue."""
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        tail = (self._head + self._size) % self._capacity
        self._buffer[tail] = value
        self._size += 1

    def dequeue(self) -> Any:
        """O(1): removes and returns the front element."""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        value = self._buffer[self._head]
        self._buffer[self._head] = None
        self._head = (self._head + 1) % self._capacity
        self._size -= 1
        if 0 < self._size <= self._capacity // 4:
            self._resize(max(1, self._capacity // 2))
        return value

    def peek(self) -> Any:
        """O(1): returns (without removing) the front element."""
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._buffer[self._head]

    def to_list(self) -> List[Any]:
        return [self._buffer[(self._head + i) % self._capacity] for i in range(self._size)]

    def __repr__(self) -> str:
        return f"ArrayQueue(front -> {self.to_list()} <- back)"


if __name__ == "__main__":
    s = ArrayStack()
    for v in [1, 2, 3]:
        s.push(v)
    print(s)
    print("pop:", s.pop())
    print(s)

    q = ArrayQueue()
    for v in ["a", "b", "c"]:
        q.enqueue(v)
    print(q)
    print("dequeue:", q.dequeue())
    print(q)
