"""
linked_list.py
===============
Part 2: Elementary Data Structures - Singly Linked Lists

A classic singly linked list with head/tail pointers and a running
size counter, supporting O(1) push_front / push_back, O(n) search,
and O(n) arbitrary insert/delete (O(1) delete-at-head).
"""

from __future__ import annotations
from typing import Any, Iterator, Optional


class Node:
    __slots__ = ("value", "next")

    def __init__(self, value: Any):
        self.value = value
        self.next: Optional["Node"] = None


class SinglyLinkedList:
    def __init__(self):
        self._head: Optional[Node] = None
        self._tail: Optional[Node] = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def __iter__(self) -> Iterator[Any]:
        node = self._head
        while node is not None:
            yield node.value
            node = node.next

    def __repr__(self) -> str:
        return "SinglyLinkedList(" + " -> ".join(str(v) for v in self) + ")"

    # ---- insertion -----------------------------------------------------

    def push_front(self, value: Any) -> None:
        """O(1): inserts a new node at the head."""
        node = Node(value)
        node.next = self._head
        self._head = node
        if self._tail is None:
            self._tail = node
        self._size += 1

    def push_back(self, value: Any) -> None:
        """O(1): inserts a new node at the tail (thanks to the tail pointer)."""
        node = Node(value)
        if self._tail is None:
            self._head = self._tail = node
        else:
            self._tail.next = node
            self._tail = node
        self._size += 1

    def insert_at(self, index: int, value: Any) -> None:
        """O(n): inserts before the node currently at `index`."""
        if not (0 <= index <= self._size):
            raise IndexError(f"index {index} out of range for size {self._size}")
        if index == 0:
            self.push_front(value)
            return
        if index == self._size:
            self.push_back(value)
            return
        prev = self._node_at(index - 1)
        node = Node(value)
        node.next = prev.next
        prev.next = node
        self._size += 1

    # ---- deletion -----------------------------------------------------

    def pop_front(self) -> Any:
        """O(1): removes and returns the head value."""
        if self._head is None:
            raise IndexError("pop_front from empty list")
        node = self._head
        self._head = node.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return node.value

    def delete_value(self, value: Any) -> bool:
        """O(n): deletes the first node matching `value`. Returns True if found."""
        prev, node = None, self._head
        while node is not None:
            if node.value == value:
                if prev is None:
                    self._head = node.next
                else:
                    prev.next = node.next
                if node is self._tail:
                    self._tail = prev
                self._size -= 1
                return True
            prev, node = node, node.next
        return False

    def delete_at(self, index: int) -> Any:
        """O(n): removes and returns the value at `index` (O(1) if index == 0)."""
        if not (0 <= index < self._size):
            raise IndexError(f"index {index} out of range for size {self._size}")
        if index == 0:
            return self.pop_front()
        prev = self._node_at(index - 1)
        target = prev.next
        prev.next = target.next
        if target is self._tail:
            self._tail = prev
        self._size -= 1
        return target.value

    # ---- traversal / search ---------------------------------------------

    def _node_at(self, index: int) -> Node:
        node = self._head
        for _ in range(index):
            node = node.next
        return node

    def get(self, index: int) -> Any:
        """O(n): returns the value at `index`."""
        if not (0 <= index < self._size):
            raise IndexError(f"index {index} out of range for size {self._size}")
        return self._node_at(index).value

    def find(self, value: Any) -> int:
        """O(n): returns the index of the first matching value, or -1 if absent."""
        for i, v in enumerate(self):
            if v == value:
                return i
        return -1

    def to_list(self) -> list:
        return list(self)


if __name__ == "__main__":
    ll = SinglyLinkedList()
    for v in [1, 2, 3]:
        ll.push_back(v)
    ll.push_front(0)
    print(ll)
    ll.insert_at(2, 99)
    print(ll)
    ll.delete_value(99)
    print(ll)
    print("pop_front:", ll.pop_front())
    print(ll)
    print("find(3):", ll.find(3))
