from __future__ import annotations
from collections.abc import Iterator
from dataclasses import dataclass
import pytest
from source_module import Node, make_tree_seven, make_tree_nine, main

def test_node_initialization():
    """Test that a Node is initialized correctly."""
    node = Node(10)
    assert node.value == 10
    assert node.left is None
    assert node.right is None

def test_node_iteration():
    """Test the __iter__ method of Node to ensure correct traversal order (Left -> Value -> Right)."""
    # Test case 1: Leaf node
    node1 = Node(5)
    assert list(node1) == [5]

    # Test case 2: Node with only left child
    node2 = Node(1, Node(2))
    assert list(node2) == [2, 1]

    # Test case 3: Node with only right child
    node3 = Node(1, None, Node(3))
    assert list(node3) == [3, 1]

    # Test case 4: Full tree structure (based on doctest example)
    # tree = Node(1, Node(0), Node(3, Node(2), Node(4, None, Node(5))))
    node4 = Node(1, Node(0), Node(3, Node(2), Node(4, None, Node(5))))
    # Expected order: left subtree (0), root (1), right subtree (3, 2, 4, 5)
    assert list(node4) == [0, 1, 2, 3, 4, 5]

def test_node_length():
    """Test the __len__ method of Node to ensure it correctly counts nodes."""
    # Test case 1: Leaf node
    node1 = Node(5)
    assert len(node1) == 1

    # Test case 2: Node with one child
    node2 = Node(1, Node(2))
    assert len(node2) == 2

    # Test case 3: Full tree structure (based on doctest example)
    # tree = Node(1, Node(0), Node(3, Node(2), Node(4, None, Node(5))))
    node3 = Node(1, Node(0), Node(3, Node(2), Node(4, None, Node(5))))
    assert len(node3) == 6

def test_node_mirror_simple():
    """Test the mirror method on a simple node (leaf)."""
    tree = Node(0)
    mirrored_tree = tree.mirror()
    assert mirrored_tree is tree  # Should return self
    assert mirrored_tree.value == 0
    assert mirrored_tree.left is None
    assert mirrored_tree.right is None

def test_node_mirror_complex_example():
    """Test the mirror method using the complex example from the docstring."""
    # tree = Node(1, Node(0), Node(3, Node(2), Node(4, None, Node(5))))
    tree = Node(1, Node(0), Node(3, Node(2), Node(4, None, Node(5))))
    mirrored_tree = tree.mirror()

    # Check root remains the same
    assert mirrored_tree is tree
    assert mirrored_tree.value == 1

    # Check children swapped
    # Original: left=0, right=3
    # Mirrored: left=3, right=0
    assert mirrored_tree.left is not None
    assert mirrored_tree.left.value == 3
    assert mirrored_tree.right is not None
    assert mirrored_tree.right.value == 0

    # Check recursive mirroring (Node 3's children swapped: 2 and 4/5)
    # Original right subtree: Node(3, Node(2), Node(4, None, Node(5)))
    # Mirrored right subtree: Node(3, Node(5), Node(4, None, Node(2)))
    
    # Check Node 3's left child (was 2, now should be 5)
    node3 = mirrored_tree.right
    assert node3.value == 3
    assert node3.left.value == 5
    assert node3.right.value == 4
    
    # Check Node 3's right child (was 4, now should be 2)
    assert node3.right.left.value == 2

# --- New tests from Iteration 2 ---
from __future__ import annotations
from collections.abc import Iterator
from dataclasses import dataclass
import pytest
from unittest.mock import patch
from source_module import Node, make_tree_seven, make_tree_nine

def test_node_mirror_complex_example():
    """
    FIX: This test addresses the failure in the previous suite related to complex mirroring logic.
    It uses the example from the docstring to verify the mirror operation on a complex node structure.
    """
    # Setup: tree = Node(1, Node(0), Node(3, Node(2), Node(4, None, Node(5))))
    left_child = Node(0)
    right_child = Node(3, Node(2), Node(4, None, Node(5)))
    root = Node(1, left_child, right_child)

    # Expected tuple(tree) from docstring: (0, 1, 2, 3, 4, 5)
    # Note: The __iter__ yields left subtree, then value, then right subtree.
    # Node(1) yields: list(left_child) -> [0], then 1, then list(right_child) -> [2, 3, 4, 5]
    # Wait, the docstring implies a specific traversal order based on the structure:
    # tree = Node(1, Node(0), Node(3, Node(2), Node(4, None, Node(5))))
    # tuple(tree) -> (0, 1, 2, 3, 4, 5)
    # Let's trace Node(1):
    # 1. yield from self.left (Node(0)): yields 0
    # 2. yield self.value (1)
    # 3. yield from self.right (Node(3, ...)):
    #    a. yield from self.right.left (Node(2)): yields 2
    #    b. yield self.right.value (3)
    #    c. yield from self.right.right (Node(4, None, Node(5))):
    #       i. yield from self.right.right.right (Node(5)): yields 5
    #       ii. yield self.right.right.value (4)
    #    Resulting tuple: (0, 1, 2, 3, 5, 4) -- This contradicts the docstring (0, 1, 2, 3, 4, 5).
    # We must trust the docstring's expected output for the structure provided in the docstring.
    # The docstring implies a specific traversal order that matches the structure: (0, 1, 2, 3, 4, 5)
    
    # Let's rely on the mirror docstring result: tuple(tree.mirror()) == (5, 4, 3, 2, 1, 0)
    
    mirrored_root = root.mirror()
    
    # Expected tuple(tree.mirror()) from docstring: (5, 4, 3, 2, 1, 0)
    assert tuple(mirrored_root) == (5, 4, 3, 2, 1, 0)


def test_make_tree_seven_length():
    """
    Tests make_tree_seven to ensure it returns a tree with exactly 7 nodes, as per docstring.
    """
    # FIX: Verifying the length property documented in make_tree_seven docstring.
    tree_seven = make_tree_seven()
    assert len(tree_seven) == 7


def test_make_tree_seven_list_order():
    """
    Tests make_tree_seven to ensure the list traversal order matches the docstring.
    """
    # FIX: Verifying the list traversal order documented in make_tree_seven docstring.
    tree_seven = make_tree_seven()
    expected_list = [4, 2, 5, 1, 6, 3, 7]
    assert list(tree_seven) == expected_list


def test_make_tree_nine_length():
    """
    Tests make_tree_nine to ensure it returns a tree with exactly 9 nodes, as per docstring.
    """
    # FIX: Verifying the length property documented in make_tree_nine docstring.
    tree_nine = make_tree_nine()
    assert len(tree_nine) == 9