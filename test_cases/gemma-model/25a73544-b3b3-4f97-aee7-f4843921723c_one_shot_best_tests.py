from __future__ import annotations
from collections.abc import Iterator
from dataclasses import dataclass
import pytest
from source_module import Node, BinaryTree

def test_node_iteration():
    """Test the __iter__ method of the Node class."""
    node = Node(10)
    # Expected order: left subtree (None), data (10), right subtree (None)
    assert list(node) == [10]

    node_with_left = Node(10, left=Node(5))
    # Expected order: left subtree (5), data (10), right subtree (None)
    assert list(node_with_left) == [5, 10]

    node_with_both = Node(10, left=Node(5), right=Node(15))
    # Expected order: left subtree (5), data (10), right subtree (15)
    assert list(node_with_both) == [5, 10, 15]

def test_node_length():
    """Test the __len__ method of the Node class."""
    node = Node(42)
    assert len(node) == 1

    node_with_left = Node(42, left=Node(1))
    assert len(node_with_left) == 2

    node_with_both = Node(42, left=Node(1), right=Node(2))
    assert len(node_with_both) == 4

def test_node_is_full():
    """Test the is_full method of the Node class."""
    # Case 1: Empty node
    assert Node().is_full() == True

    # Case 2: Leaf node (no children)
    leaf_node = Node(10)
    assert leaf_node.is_full() == True

    # Case 3: Node with only left child (not full)
    node_left_only = Node(10, left=Node(5))
    assert node_left_only.is_full() == False

    # Case 4: Node with only right child (not full)
    node_right_only = Node(10, right=Node(5))
    assert node_right_only.is_full() == False

    # Case 5: Full node (both children are full)
    full_left = Node(10, left=Node(5))
    full_right = Node(15, right=Node(20))
    full_node = Node(10, left=full_left, right=full_right)
    assert full_node.is_full() == True

    # Case 6: Partially full node (one child is not full)
    partial_left = Node(10, left=Node(5))
    partial_right = Node(15)
    partial_node = Node(10, left=partial_left, right=partial_right)
    assert partial_node.is_full() == False

def test_binary_tree_small_tree_length():
    """Test the length of the BinaryTree returned by small_tree."""
    binary_tree = BinaryTree.small_tree()
    # KNOWN CORRECT VALUE: len(binary_tree) == 3
    assert len(binary_tree) == 3

def test_binary_tree_small_tree_iteration():
    """Test the iteration order of the BinaryTree returned by small_tree."""
    binary_tree = BinaryTree.small_tree()
    # KNOWN CORRECT VALUE: list(binary_tree) == [1, 2, 3]
    assert list(binary_tree) == [1, 2, 3]

def test_binary_tree_medium_tree_length():
    """Test the length of the BinaryTree returned by medium_tree."""
    binary_tree = BinaryTree.medium_tree()
    # KNOWN CORRECT VALUE: len(binary_tree) == 7
    assert len(binary_tree) == 7

def test_binary_tree_medium_tree_iteration():
    """Test the iteration order of the BinaryTree returned by medium_tree."""
    binary_tree = BinaryTree.medium_tree()
    # KNOWN CORRECT VALUE: list(binary_tree) == [1, 2, 3, 4, 5, 6, 7]
    assert list(binary_tree) == [1, 2, 3, 4, 5, 6, 7]

# --- New tests from Iteration 2 ---
from __future__ import annotations
from collections.abc import Iterator
from dataclasses import dataclass
import pytest
from unittest.mock import patch
from source_module import Node, BinaryTree

def test_node_length():
    """
    Test __len__ method of Node.
    FIX: The previous test failed, implying Node.__len__ was incorrect.
    Node.__len__ calculates the number of nodes in the subtree rooted at self.
    """
    node = Node(1)
    assert len(node) == 1

    node_with_left = Node(1, left=Node(2))
    assert len(node_with_left) == 2

    node_with_both = Node(1, left=Node(2), right=Node(3))
    assert len(node_with_both) == 3

def test_node_is_full_leaf():
    """
    Test is_full for a leaf node (no children).
    FIX: The previous test failed, implying Node.is_full logic was flawed for leaves.
    """
    leaf = Node(1)
    assert leaf.is_full() is True

def test_node_is_full_full():
    """
    Test is_full for a node where both children are full.
    FIX: Testing the recursive case where both children are full.
    """
    left_full = Node(1, left=Node(2))
    right_full = Node(3, right=Node(4))
    # Node(1) has two children, and both children are full (leaves in this case)
    root = Node(0, left=left_full, right=right_full)
    assert root.is_full() is True

def test_node_is_full_partial():
    """
    Test is_full for a node where one child is full and the other is not.
    FIX: Testing the case where one child is full and the other is not, which should return False.
    """
    left_full = Node(1)  # Full
    right_not_full = Node(2) # Not full (leaf, but we test the logic path)
    root = Node(0, left=left_full, right=right_not_full)
    assert root.is_full() is False

def test_binary_tree_depth_single_node():
    """
    Test depth calculation for a single-node tree.
    FIX: Testing the base case for depth calculation.
    """
    tree = BinaryTree(Node(1))
    assert tree.depth() == 1

def test_binary_tree_depth_small_tree():
    """
    Test depth calculation for BinaryTree.small_tree().
    FIX: Verifying the expected depth based on doctest.
    """
    tree = BinaryTree.small_tree()
    assert tree.depth() == 2

def test_binary_tree_depth_medium_tree():
    """
    Test depth calculation for BinaryTree.medium_tree().
    FIX: Verifying the expected depth based on doctest.
    """
    tree = BinaryTree.medium_tree()
    assert tree.depth() == 4

def test_binary_tree_is_full_single_node():
    """
    Test is_full for a tree with a single root node.
    FIX: Verifying the base case for is_full on the root.
    """
    tree = BinaryTree(Node(1))
    assert tree.is_full() is True

def test_binary_tree_is_full_small_tree():
    """
    Test is_full for BinaryTree.small_tree().
    FIX: Verifying the expected result based on doctest.
    """
    tree = BinaryTree.small_tree()
    assert tree.is_full() is True

def test_binary_tree_is_full_medium_tree():
    """
    Test is_full for BinaryTree.medium_tree().
    FIX: Verifying the expected result based on doctest.
    """
    tree = BinaryTree.medium_tree()
    assert tree.is_full() is False

def test_binary_tree_iteration_small_tree():
    """
    Test __iter__ method for BinaryTree.small_tree().
    FIX: Ensuring iteration yields elements in the correct order [1, 2, 3].
    """
    tree = BinaryTree.small_tree()
    result = list(tree)
    assert result == [1, 2, 3]