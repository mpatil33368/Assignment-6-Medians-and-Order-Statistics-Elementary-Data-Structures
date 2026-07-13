"""
test_data_structures.py
=========================
Unit tests for Part 2 (DynamicArray, Matrix, ArrayStack, ArrayQueue,
SinglyLinkedList, RootedTree).

Run with:  python3 -m pytest test_data_structures.py -v
       or:  python3 test_data_structures.py
"""

import sys
import unittest

sys.path.insert(0, "../part2")
from array_matrix import DynamicArray, Matrix
from stack_queue import ArrayStack, ArrayQueue
from linked_list import SinglyLinkedList
from rooted_tree import RootedTree


class TestDynamicArray(unittest.TestCase):
    def test_append_and_get(self):
        a = DynamicArray()
        for v in range(10):
            a.append(v)
        self.assertEqual(len(a), 10)
        self.assertEqual(list(a), list(range(10)))

    def test_insert(self):
        a = DynamicArray()
        for v in [1, 2, 4]:
            a.append(v)
        a.insert(2, 3)
        self.assertEqual(list(a), [1, 2, 3, 4])

    def test_insert_bounds(self):
        a = DynamicArray()
        a.append(1)
        with self.assertRaises(IndexError):
            a.insert(5, 0)

    def test_delete(self):
        a = DynamicArray()
        for v in [1, 2, 3, 4]:
            a.append(v)
        removed = a.delete(1)
        self.assertEqual(removed, 2)
        self.assertEqual(list(a), [1, 3, 4])

    def test_set_get(self):
        a = DynamicArray()
        a.append(10)
        a.set(0, 99)
        self.assertEqual(a.get(0), 99)

    def test_grows_beyond_initial_capacity(self):
        a = DynamicArray(initial_capacity=2)
        for v in range(100):
            a.append(v)
        self.assertEqual(len(a), 100)
        self.assertEqual(list(a), list(range(100)))

    def test_out_of_range_raises(self):
        a = DynamicArray()
        with self.assertRaises(IndexError):
            a.get(0)


class TestMatrix(unittest.TestCase):
    def test_get_set(self):
        m = Matrix(2, 2)
        m.set(0, 1, 5)
        self.assertEqual(m.get(0, 1), 5)
        self.assertEqual(m.get(1, 1), 0)

    def test_addition(self):
        m1 = Matrix(2, 2, fill=1)
        m2 = Matrix(2, 2, fill=2)
        result = m1.add(m2)
        self.assertEqual(result.to_list(), [[3, 3], [3, 3]])

    def test_addition_dimension_mismatch(self):
        m1 = Matrix(2, 2)
        m2 = Matrix(3, 2)
        with self.assertRaises(ValueError):
            m1.add(m2)

    def test_multiplication(self):
        m1 = Matrix(2, 2)
        m1.set(0, 0, 1); m1.set(0, 1, 2); m1.set(1, 0, 3); m1.set(1, 1, 4)
        m2 = Matrix(2, 2)
        m2.set(0, 0, 5); m2.set(0, 1, 6); m2.set(1, 0, 7); m2.set(1, 1, 8)
        result = m1.multiply(m2)
        self.assertEqual(result.to_list(), [[19, 22], [43, 50]])

    def test_insert_delete_row(self):
        m = Matrix(2, 2, fill=0)
        m.insert_row(1, [7, 8])
        self.assertEqual(m.rows, 3)
        self.assertEqual(m.to_list()[1], [7, 8])
        removed = m.delete_row(1)
        self.assertEqual(removed, [7, 8])
        self.assertEqual(m.rows, 2)


class TestArrayStack(unittest.TestCase):
    def test_push_pop_order(self):
        s = ArrayStack()
        for v in [1, 2, 3]:
            s.push(v)
        self.assertEqual(s.pop(), 3)
        self.assertEqual(s.pop(), 2)
        self.assertEqual(s.peek(), 1)
        self.assertEqual(len(s), 1)

    def test_pop_empty_raises(self):
        s = ArrayStack()
        with self.assertRaises(IndexError):
            s.pop()

    def test_is_empty(self):
        s = ArrayStack()
        self.assertTrue(s.is_empty())
        s.push(1)
        self.assertFalse(s.is_empty())


class TestArrayQueue(unittest.TestCase):
    def test_enqueue_dequeue_order(self):
        q = ArrayQueue()
        for v in ["a", "b", "c"]:
            q.enqueue(v)
        self.assertEqual(q.dequeue(), "a")
        self.assertEqual(q.dequeue(), "b")
        self.assertEqual(q.peek(), "c")
        self.assertEqual(len(q), 1)

    def test_dequeue_empty_raises(self):
        q = ArrayQueue()
        with self.assertRaises(IndexError):
            q.dequeue()

    def test_wraparound_after_growth(self):
        # Forces the circular buffer to wrap and resize repeatedly.
        q = ArrayQueue(initial_capacity=2)
        for i in range(20):
            q.enqueue(i)
        drained = [q.dequeue() for _ in range(20)]
        self.assertEqual(drained, list(range(20)))

    def test_interleaved_enqueue_dequeue(self):
        q = ArrayQueue(initial_capacity=2)
        q.enqueue(1); q.enqueue(2)
        self.assertEqual(q.dequeue(), 1)
        q.enqueue(3); q.enqueue(4)
        self.assertEqual(q.dequeue(), 2)
        self.assertEqual(q.dequeue(), 3)
        self.assertEqual(q.dequeue(), 4)


class TestSinglyLinkedList(unittest.TestCase):
    def test_push_back_front(self):
        ll = SinglyLinkedList()
        ll.push_back(2)
        ll.push_back(3)
        ll.push_front(1)
        self.assertEqual(ll.to_list(), [1, 2, 3])

    def test_insert_at(self):
        ll = SinglyLinkedList()
        for v in [1, 2, 4]:
            ll.push_back(v)
        ll.insert_at(2, 3)
        self.assertEqual(ll.to_list(), [1, 2, 3, 4])

    def test_pop_front(self):
        ll = SinglyLinkedList()
        for v in [1, 2, 3]:
            ll.push_back(v)
        self.assertEqual(ll.pop_front(), 1)
        self.assertEqual(ll.to_list(), [2, 3])

    def test_delete_value(self):
        ll = SinglyLinkedList()
        for v in [1, 2, 3]:
            ll.push_back(v)
        self.assertTrue(ll.delete_value(2))
        self.assertEqual(ll.to_list(), [1, 3])
        self.assertFalse(ll.delete_value(99))

    def test_delete_at_updates_tail(self):
        ll = SinglyLinkedList()
        for v in [1, 2, 3]:
            ll.push_back(v)
        ll.delete_at(2)  # removes tail (3)
        ll.push_back(4)  # should correctly attach after new tail (2)
        self.assertEqual(ll.to_list(), [1, 2, 4])

    def test_find(self):
        ll = SinglyLinkedList()
        for v in [10, 20, 30]:
            ll.push_back(v)
        self.assertEqual(ll.find(20), 1)
        self.assertEqual(ll.find(999), -1)

    def test_pop_front_empty_raises(self):
        ll = SinglyLinkedList()
        with self.assertRaises(IndexError):
            ll.pop_front()


class TestRootedTree(unittest.TestCase):
    def test_add_child_and_preorder(self):
        t = RootedTree("root")
        a = t.add_child(t.root, "a")
        t.add_child(t.root, "b")
        t.add_child(a, "c")
        self.assertEqual(t.preorder(), ["root", "a", "c", "b"])
        self.assertEqual(len(t), 4)

    def test_height(self):
        t = RootedTree("root")
        self.assertEqual(t.height(), 0)
        a = t.add_child(t.root, "a")
        t.add_child(a, "b")
        self.assertEqual(t.height(), 2)

    def test_find(self):
        t = RootedTree("root")
        a = t.add_child(t.root, "a")
        t.add_child(a, "target")
        node = t.find("target")
        self.assertIsNotNone(node)
        self.assertEqual(node.depth(), 2)
        self.assertIsNone(t.find("missing"))

    def test_remove_subtree(self):
        t = RootedTree("root")
        a = t.add_child(t.root, "a")
        t.add_child(a, "b")
        t.add_child(a, "c")
        removed_count = t.remove_subtree(a)
        self.assertEqual(removed_count, 3)
        self.assertEqual(t.preorder(), ["root"])

    def test_remove_root_raises(self):
        t = RootedTree("root")
        with self.assertRaises(ValueError):
            t.remove_subtree(t.root)


if __name__ == "__main__":
    unittest.main(verbosity=2)
