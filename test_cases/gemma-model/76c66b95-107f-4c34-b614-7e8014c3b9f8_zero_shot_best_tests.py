from __future__ import annotations
import pytest
from source_module import KDNode

def test_kdnode_initialization_with_only_point():
    """Test initializing a KDNode with only the point."""
    point = [1.0, 2.0]
    node = KDNode(point=point)
    assert node.point == point
    assert node.left is None
    assert node.right is None

def test_kdnode_initialization_with_left_child():
    """Test initializing a KDNode with a left child."""
    point = [5.0, 8.0]
    left_point = [1.0, 3.0]
    left_node = KDNode(point=left_point)
    node = KDNode(point=point, left=left_node)
    assert node.point == point
    assert node.left is left_node
    assert node.right is None

def test_kdnode_initialization_with_right_child():
    """Test initializing a KDNode with a right child."""
    point = [5.0, 8.0]
    right_point = [9.0, 1.0]
    right_node = KDNode(point=right_point)
    node = KDNode(point=point, right=right_node)
    assert node.point == point
    assert node.left is None
    assert node.right is right_node

def test_kdnode_initialization_with_both_children():
    """Test initializing a KDNode with both left and right children."""
    point = [5.0, 8.0]
    left_point = [1.0, 3.0]
    right_point = [9.0, 1.0]
    left_node = KDNode(point=left_point)
    right_node = KDNode(point=right_point)
    node = KDNode(point=point, left=left_node, right=right_node)
    assert node.point == point
    assert node.left is left_node
    assert node.right is right_node

def test_kdnode_initialization_with_none_children():
    """Test initializing a KDNode explicitly with None for children."""
    point = [10.0, 20.0]
    node = KDNode(point=point, left=None, right=None)
    assert node.point == point
    assert node.left is None
    assert node.right is None

def test_kdnode_initialization_with_empty_point_list():
    """Test initializing a KDNode with an empty list as the point."""
    point = []
    node = KDNode(point=point)
    assert node.point == []
    assert node.left is None
    assert node.right is None