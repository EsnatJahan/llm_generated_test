from __future__ import annotations
from dataclasses import dataclass
import pytest
from source_module import Node

def test_node_depth_single_node():
    """Test the depth of a single node."""
    root = Node(1)
    assert root.depth() == 1

def test_node_depth_left_child():
    """Test the depth when a node has only a left child."""
    root = Node(1)
    root.left = Node(2)
    assert root.depth() == 2

def test_node_depth_right_child():
    """Test the depth when a node has only a right child."""
    root = Node(1)
    root.right = Node(3)
    assert root.depth() == 2

def test_node_depth_no_children():
    """Test the depth of a node with no children (leaf node)."""
    root = Node(1)
    assert root.depth() == 1

def test_node_depth_complex_structure():
    """Test the depth calculation for a more complex tree structure."""
    # Structure:
    #     1
    #    / \
    #   2   3
    #  /
    # 4
    root = Node(1)
    node2 = Node(2)
    node3 = Node(3)
    node4 = Node(4)

    root.left = node2
    root.right = node3
    node2.left = node4

    # Depth calculation:
    # root (1): max(depth(2), depth(3)) + 1 = max(2, 1) + 1 = 3
    # node2 (2): max(depth(4), 0) + 1 = max(1, 0) + 1 = 2
    # node3 (3): 1
    # node4 (4): 1

    # Re-evaluating based on Node.depth() logic:
    # node4.depth() = 1
    # node2.depth() = max(node4.depth(), 0) + 1 = max(1, 0) + 1 = 2
    # node3.depth() = 1
    # root.depth() = max(node2.depth(), node3.depth()) + 1 = max(2, 1) + 1 = 3

    assert root.depth() == 3

def test_node_diameter_single_node():
    """Test the diameter of a single node."""
    root = Node(1)
    assert root.diameter() == 1

def test_node_diameter_left_child():
    """Test the diameter when a node has only a left child."""
    root = Node(1)
    root.left = Node(2)
    # Expected: left_depth(1) + right_depth(0) + 1 = 1 + 0 + 1 = 2
    assert root.diameter() == 2

def test_node_diameter_right_child():
    """Test the diameter when a node has only a right child."""
    root = Node(1)
    root.right = Node(3)
    # Expected: left_depth(0) + right_depth(1) + 1 = 0 + 1 + 1 = 2
    assert root.diameter() == 2

def test_node_diameter_complex_structure_from_doctest():
    """Test the diameter calculation based on the provided doctest example."""
    # Structure implied by doctest:
    # root = Node(1)
    # root.left = Node(2)
    # root.right = Node(3)
    # Diameter calculation: left_depth(1) + right_depth(1) + 1 = 3
    root = Node(1)
    node2 = Node(2)
    node3 = Node(3)

    root.left = node2
    root.right = node3

    # node2 and node3 are leaves, so their depth is 1.
    # root.diameter() = node2.depth() + node3.depth() + 1 = 1 + 1 + 1 = 3
    assert root.diameter() == 3

def test_node_diameter_deep_structure():
    """Test the diameter calculation for a deeper structure."""
    # Structure:
    #     1
    #    / \
    #   2   3
    #  /
    # 4
    root = Node