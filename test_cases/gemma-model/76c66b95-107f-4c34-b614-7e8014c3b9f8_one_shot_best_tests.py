from __future__ import annotations
import pytest
from source_module import KDNode

def test_kdnode_initialization_basic():
    """Test initialization of KDNode with a point and no children."""
    point = [1.0, 2.0]
    node = KDNode(point=point)
    assert node.point == point
    assert node.left is None
    assert node.right is None

def test_kdnode_initialization_with_children():
    """Test initialization of KDNode with left and right children."""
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
    """Test initialization of KDNode explicitly setting children to None."""
    point = [10.0, 20.0]
    node = KDNode(point=point, left=None, right=None)
    
    assert node.point == point
    assert node.left is None
    assert node.right is None

def test_kdnode_initialization_with_none_children_explicit():
    """Test initialization of KDNode explicitly passing None for children."""
    point = [3.0, 4.0]
    node = KDNode(point=point, left=None, right=None)
    
    assert node.point == point
    assert node.left is None
    assert node.right is None