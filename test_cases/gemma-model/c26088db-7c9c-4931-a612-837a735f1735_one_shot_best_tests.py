from __future__ import annotations
from collections import defaultdict
from dataclasses import dataclass
import pytest
from source_module import *

def test_make_tree_structure():
    """Tests if make_tree returns a tree with the expected root value."""
    root = make_tree()
    assert root.val == 3
    assert root.left is not None
    assert root.right is not None
    assert root.left.val == 9
    assert root.right.val == 20
    assert root.right.left.val == 15
    assert root.right.right.val == 7

def test_binary_tree_right_side_view_normal_case():
    """Tests binary_tree_right_side_view with the standard make_tree."""
    root = make_tree()
    expected = [3, 20, 7]
    result = binary_tree_right_side_view(root)
    assert result == expected

def test_binary_tree_right_side_view_empty_tree():
    """Tests binary_tree_right_side_view with a None root."""
    result = binary_tree_right_side_view(None)
    assert result == []

def test_binary_tree_left_side_view_normal_case():
    """Tests binary_tree_left_side_view with the standard make_tree."""
    root = make_tree()
    expected = [3, 9, 15]
    result = binary_tree_left_side_view(root)
    assert result == expected

def test_binary_tree_left_side_view_empty_tree():
    """Tests binary_tree_left_side_view with a None root."""
    result = binary_tree_left_side_view(None)
    assert result == []

def test_binary_tree_top_side_view_normal_case():
    """Tests binary_tree_top_side_view with the standard make_tree."""
    root = make_tree()
    expected = [9, 3, 20, 7]
    result = binary_tree_top_side_view(root)
    assert result == expected

def test_binary_tree_top_side_view_empty_tree():
    """Tests binary_tree_top_side_view with a None root."""
    result = binary_tree_top_side_view(None)
    assert result == []

def test_binary_tree_bottom_side_view_normal_case():
    """Tests binary_tree_bottom_side_view with the standard make_tree."""
    root = make_tree()
    expected = [9, 15, 20, 7]
    result = binary_tree_bottom_side_view(root)
    assert result == expected

def test_binary_tree_bottom_side_view_empty_tree():
    """Tests binary_tree_bottom_side_view with a None root."""
    result = binary_tree_bottom_side_view(None)
    assert result == []

def test_depth_first_search_on_single_node():
    """Tests depth_first_search on a tree with only a root."""
    root = TreeNode(10)
    view = []
    depth_first_search(root, 0, view)
    # Since depth=0 == len(view)=0, it appends root.val=10
    assert view == [10]

def test_depth_first_search_on_complex_tree():
    """Tests depth_first_search traversal logic on make_tree."""
    root = make_tree() # 3(L:9, R:20(L:15, R:7))
    view = []
    # The DFS implementation visits root, then right, then left.
    # Depth 0: root=3. depth == len(view) (0==0) -> view=[3]
    # Recurse right (20, depth=1)
    #   Depth 1: node=20. depth == len(view) (1==1) -> view=[3, 20]
    #   Recurse right (7, depth=2)
    #     Depth 2: node=7

# --- New tests from Iteration 2 ---
from __future__ import annotations
from collections import defaultdict
from dataclasses import dataclass
import pytest
from unittest.mock import patch
from source_module import TreeNode, make_tree, binary_tree_right_side_view, binary_tree_left_side_view, binary_tree_top_side_view, binary_tree_bottom_side_view

def test_make_tree_val():
    """Test that make_tree returns the root node with value 3."""
    # FIX: Ensure the basic structure creation is correct based on doctest.
    root = make_tree()
    assert root.val == 3

def test_binary_tree_right_side_view_normal_case():
    """Test binary_tree_right_side_view with the standard tree structure."""
    # FIX: Re-verifying the documented expected output for the standard tree.
    expected = [3, 20, 7]
    result = binary_tree_right_side_view(make_tree())
    assert result == expected

def test_binary_tree_right_side_view_empty_tree():
    """Test binary_tree_right_side_view when the root is None."""
    # FIX: Testing the base case for an empty tree as documented.
    expected = []
    result = binary_tree_right_side_view(None)
    assert result == expected

def test_binary_tree_left_side_view_normal_case():
    """Test binary_tree_left_side_view with the standard tree structure."""
    # FIX: Re-verifying the documented expected output for the standard tree.
    expected = [3, 9, 15]
    result = binary_tree_left_side_view(make_tree())
    assert result == expected

def test_binary_tree_left_side_view_empty_tree():
    """Test binary_tree_left_side_view when the root is None."""
    # FIX: Testing the base case for an empty tree as documented.
    expected = []
    result = binary_tree_left_side_view(None)
    assert result == expected

def test_binary_tree_top_side_view_normal_case():
    """Test binary_tree_top_side_view with the standard tree structure."""
    # FIX: Re-verifying the documented expected output for the standard tree.
    expected = [9, 3, 20, 7]
    result = binary_tree_top_side_view(make_tree())
    assert result == expected

def test_binary_tree_top_side_view_empty_tree():
    """Test binary_tree_top_side_view when the root is None."""
    # FIX: Testing the base case for an empty tree as documented.
    expected = []
    result = binary_tree_top_side_view(None)
    assert result == expected

def test_binary_tree_bottom_side_view_normal_case():
    """Test binary_tree_bottom_side_view with the standard tree structure."""
    # FIX: Re-verifying the documented expected output for the standard tree.
    expected = [9, 15, 20, 7]
    result = binary_tree_bottom_side_view(make_tree())
    assert result == expected

def test_binary_tree_bottom_side_view_empty_tree():
    """Test binary_tree_bottom_side_view when the root is None."""
    # FIX: Testing the base case for an empty tree as documented.
    expected = []
    result = binary_tree_bottom_side_view(None)
    assert result == expected

def test_binary_tree_skewed_left():
    """Test binary_tree_right_side_view on a skewed left tree (e.g., 3 -> 9 -> 15)."""
    # FIX: Creating a specific edge case (skewed tree) to ensure traversal logic holds.
    skewed_root = TreeNode(3, TreeNode(9, TreeNode(15)))
    # Right side view: [3, 9, 15]
    expected = [3, 9, 15]
    result = binary_tree_right_side_view(skewed_root)
    assert result == expected

def test_binary_tree_skewed_right():
    """Test binary_tree_right_side_view on a skewed right tree (e.g., 3 -> 20 -> 7)."""
    # FIX: Creating a specific edge case