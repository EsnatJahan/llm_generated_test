from __future__ import annotations
from collections.abc import Iterator
from dataclasses import dataclass
import pytest
from source_module import Node, BinaryTree

def test_node_iteration():
    """Test the __iter__ method of a Node to ensure it yields data in the correct order (left, data, right)."""
    node = Node(5)
    left_node = Node(2)
    right_node = Node(8)
    node.left = left_node
    node.right = right_node

    expected_sequence = [2, 5, 8]
    assert list(node) == expected_sequence

def test_node_length():
    """Test the __len__ method of a Node."""
    node = Node(10)
    node.left = Node(20)
    node.right = Node(30)
    # Length should be 3 (20, 10, 30)
    assert len(node) == 3

def test_node_is_full_empty():
    """Test is_full for an empty node."""
    node = Node(1)
    assert node.is_full() == True

def test_node_is_full_leaf():
    """Test is_full for a leaf node (no children)."""
    node = Node(10)
    assert node.is_full() == True

def test_node_is_full_internal_not_full():
    """Test is_full for an internal node where one child is missing."""
    node = Node(10)
    node.left = Node(20)
    # right is None
    assert node.is_full() == False

def test_node_is_full_internal_full():
    """Test is_full for an internal node where both children are full."""
    node = Node(10)
    left = Node(20)
    right = Node(30)
    # Both children are leaves, so they are full.
    assert left.is_full() == True
    assert right.is_full() == True
    assert node.is_full() == True

def test_binary_tree_small_tree_length():
    """Test the length of BinaryTree.small_tree() based on documentation."""
    binary_tree = BinaryTree.small_tree()
    assert len(binary_tree) == 3

def test_binary_tree_small_tree_iteration():
    """Test the iteration order of BinaryTree.small_tree() based on documentation."""
    binary_tree = BinaryTree.small_tree()
    # Expected sequence: [1, 2, 3]
    assert list(binary_tree) == [1, 2, 3]

def test_binary_tree_small_tree_depth():
    """Test the depth of BinaryTree.small_tree() based on documentation."""
    binary_tree = BinaryTree.small_tree()
    assert binary_tree.depth() == 2

def test_binary_tree_small_tree_is_full():
    """Test if BinaryTree.small_tree() is full based on documentation."""
    binary_tree = BinaryTree.small_tree()
    assert binary_tree.is_full() == True

def test_binary_tree_medium_tree_length():
    """Test the length of BinaryTree.medium_tree() based on documentation."""
    binary_tree = BinaryTree.medium_tree()
    assert len(binary_tree) == 7

def test_binary_tree_medium_tree_iteration():
    """Test the iteration order of BinaryTree.medium_tree() based on documentation."""
    binary_tree = BinaryTree.medium_tree()
    # Expected sequence: [1, 2, 3, 4, 5, 6, 7]
    assert list(binary_tree) == [1, 2, 3, 4, 5, 6, 7]

def test_binary_tree_medium_tree_depth():
    """Test the depth of BinaryTree.medium_tree() based on documentation."""
    binary_tree = BinaryTree.medium_tree()
    assert binary_tree.depth() == 4

def test_binary_tree_medium_tree_is_full():
    """Test if BinaryTree.medium_tree() is full based on documentation."""
    binary_tree = BinaryTree.medium_tree()
    assert binary_tree.is_full() == False