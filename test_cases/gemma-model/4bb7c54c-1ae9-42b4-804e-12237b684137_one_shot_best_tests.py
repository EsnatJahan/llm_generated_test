from __future__ import annotations
from dataclasses import dataclass
import pytest
from source_module import Node

def test_node_depth_single_node():
    """Test the depth of a single node."""
    root = Node(1)
    assert root.depth() == 1

def test_node_depth_left_child():
    """Test the depth calculation when only a left child exists."""
    root = Node(1)
    root.left = Node(2)
    assert root.depth() == 2
    assert root.left.depth() == 1

def test_node_depth_right_child():
    """Test the depth calculation when only a right child exists."""
    root = Node(1)
    root.right = Node(3)
    assert root.depth() == 2
    assert root.right.depth() == 1

def test_node_depth_both_children():
    """Test the depth calculation when both left and right children exist."""
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    # Based on doctest: root.depth() should be max(left_depth, right_depth) + 1
    # left_depth = 1, right_depth = 1. max(1, 1) + 1 = 2
    assert root.depth() == 2
    assert root.left.depth() == 1
    assert root.right.depth() == 1

def test_node_depth_null_children():
    """Test the depth calculation for a node with no children."""
    root = Node(10)
    assert root.depth() == 1

def test_node_diameter_single_node():
    """Test the diameter of a single node."""
    root = Node(1)
    assert root.diameter() == 1

def test_node_diameter_left_child():
    """Test the diameter calculation when only a left child exists."""
    root = Node(1)
    root.left = Node(2)
    # Based on doctest: root.diameter() should be left_depth + right_depth + 1
    # left_depth = 1, right_depth = 0. 1 + 0 + 1 = 2
    assert root.diameter() == 2
    assert root.left.diameter() == 1

def test_node_diameter_right_child():
    """Test the diameter calculation when only a right child exists."""
    root = Node(1)
    root.right = Node(3)
    # Based on doctest: root.diameter() should be left_depth + right_depth + 1
    # left_depth = 0, right_depth = 1. 0 + 1 + 1 = 2
    assert root.diameter() == 2
    assert root.right.diameter() == 1

def test_node_diameter_both_children():
    """Test the diameter calculation when both left and right children exist."""
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    # Based on doctest: root.diameter() should be left_depth + right_depth + 1
    # left_depth = 1, right_depth = 1. 1 + 1 + 1 = 3
    assert root.diameter() == 3
    assert root.left.diameter() == 1
    assert root.right.diameter() == 1

def test_node_diameter_null_children():
    """Test the diameter calculation for a node with no children."""
    root = Node(50)
    assert root.diameter() == 1