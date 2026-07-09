from __future__ import annotations
from collections import defaultdict
from dataclasses import dataclass
import pytest
from source_module import *

def test_make_tree_returns_correct_root_value():
    """Tests if make_tree returns a TreeNode with the expected root value."""
    root = make_tree()
    assert root.val == 3

def test_make_tree_structure():
    """Tests the structure of the tree created by make_tree."""
    root = make_tree()
    assert root.val == 3
    assert root.left is not None and root.left.val == 9
    assert root.right is not None and root.right.val == 20
    assert root.left.left is None
    assert root.left.right is None
    assert root.right.left.val == 15
    assert root.right.left.left is None
    assert root.right.left.right is None
    assert root.right.right.val == 7
    assert root.right.right.left is None
    assert root.right.right.right is None

def test_binary_tree_right_side_view_with_non_empty_tree():
    """Tests binary_tree_right_side_view with the standard tree structure."""
    root = make_tree()
    expected = [3, 20, 7]
    result = binary_tree_right_side_view(root)
    assert result == expected

def test_binary_tree_right_side_view_with_none_input():
    """Tests binary_tree_right_side_view when the root is None."""
    root = None
    expected = []
    result = binary_tree_right_side_view(root)
    assert result == expected

def test_binary_tree_right_side_view_single_node():
    """Tests right side view for a tree with only a root node."""
    root = TreeNode(10)
    expected = [10]
    result = binary_tree_right_side_view(root)
    assert result == expected

def test_binary_tree_left_side_view_with_non_empty_tree():
    """Tests binary_tree_left_side_view with the standard tree structure."""
    root = make_tree()
    expected = [3, 9, 15]
    result = binary_tree_left_side_view(root)
    assert result == expected

def test_binary_tree_left_side_view_with_none_input():
    """Tests binary_tree_left_side_view when the root is None."""
    root = None
    expected = []
    result = binary_tree_left_side_view(root)
    assert result == expected

def test_binary_tree_left_side_view_single_node():
    """Tests left side view for a tree with only a root node."""
    root = TreeNode(10)
    expected = [10]
    result = binary_tree_left_side_view(root)
    assert result == expected

def test_binary_tree_top_side_view_with_non_empty_tree():
    """Tests binary_tree_top_side_view with the standard tree structure."""
    root = make_tree()
    expected = [9, 3, 20, 7]
    result = binary_tree_top_side_view(root)
    assert result == expected

def test_binary_tree_top_side_view_with_none_input():
    """Tests binary_tree_top_side_view when the root is None."""
    root = None
    expected = []
    result = binary_tree_top_side_view(root)
    assert result == expected

def test_binary_tree_bottom_side_view_with_non_empty_tree():
    """Tests binary_tree_bottom_side_view with the standard tree structure."""
    root = make_tree()
    expected = [9, 15, 20, 7]
    result = binary_tree_bottom_side_view(root)
    assert result == expected