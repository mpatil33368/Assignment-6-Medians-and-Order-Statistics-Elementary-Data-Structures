"""
rooted_tree.py
===============
Part 2 (Optional): Rooted Trees using Linked Nodes

Represents a general (not necessarily binary) rooted tree where each
node keeps a linked list of children pointers -- the "left-child,
right-sibling" idea generalized: here each node holds a Python list of
child references, which is itself conceptually just a chain of linked
pointers, consistent with representing trees "using linked lists to
represent the nodes and their relationships" as the assignment allows.
"""

from __future__ import annotations
from typing import Any, List, Optional


class TreeNode:
    def __init__(self, value: Any):
        self.value = value
        self.parent: Optional["TreeNode"] = None
        self.children: List["TreeNode"] = []

    def add_child(self, value: Any) -> "TreeNode":
        """O(1): creates and links a new child node under this node."""
        child = TreeNode(value)
        child.parent = self
        self.children.append(child)
        return child

    def remove_child(self, child: "TreeNode") -> bool:
        """O(c) where c = number of this node's children."""
        if child in self.children:
            self.children.remove(child)
            child.parent = None
            return True
        return False

    def is_leaf(self) -> bool:
        return len(self.children) == 0

    def depth(self) -> int:
        """O(h) where h = depth of this node (walks up to the root)."""
        d, node = 0, self
        while node.parent is not None:
            d += 1
            node = node.parent
        return d

    def __repr__(self) -> str:
        return f"TreeNode({self.value})"


class RootedTree:
    """A rooted tree with traversal and search utilities."""

    def __init__(self, root_value: Any):
        self.root = TreeNode(root_value)
        self._size = 1

    def __len__(self) -> int:
        return self._size

    def add_child(self, parent: TreeNode, value: Any) -> TreeNode:
        node = parent.add_child(value)
        self._size += 1
        return node

    def remove_subtree(self, node: TreeNode) -> int:
        """O(k) where k = size of the removed subtree. Returns nodes removed."""
        if node is self.root:
            raise ValueError("cannot remove the root")
        removed = self._count_nodes(node)
        node.parent.remove_child(node)
        self._size -= removed
        return removed

    def _count_nodes(self, node: TreeNode) -> int:
        return 1 + sum(self._count_nodes(c) for c in node.children)

    def find(self, value: Any) -> Optional[TreeNode]:
        """O(n): BFS search for the first node with a matching value."""
        queue = [self.root]
        while queue:
            node = queue.pop(0)
            if node.value == value:
                return node
            queue.extend(node.children)
        return None

    def preorder(self) -> List[Any]:
        """O(n): root, then each subtree left-to-right."""
        result = []

        def _walk(node: TreeNode):
            result.append(node.value)
            for c in node.children:
                _walk(c)

        _walk(self.root)
        return result

    def height(self) -> int:
        """O(n): length of the longest root-to-leaf path (root-only tree has height 0)."""
        def _h(node: TreeNode) -> int:
            if node.is_leaf():
                return 0
            return 1 + max(_h(c) for c in node.children)

        return _h(self.root)


if __name__ == "__main__":
    t = RootedTree("Procurement")
    p2p = t.add_child(t.root, "P2P")
    s2c = t.add_child(t.root, "S2C")
    t.add_child(p2p, "Requisition")
    t.add_child(p2p, "PO Approval")
    t.add_child(s2c, "Sourcing Event")

    print("Preorder:", t.preorder())
    print("Height:", t.height())
    print("Size:", len(t))

    node = t.find("Requisition")
    print("Found node depth:", node.depth())

    t.remove_subtree(p2p)
    print("After removing P2P subtree:", t.preorder())
    print("Size:", len(t))
