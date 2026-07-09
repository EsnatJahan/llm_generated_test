from __future__ import annotations
from dataclasses import dataclass
import sys
import pytest
from source_module import *

def test_solver_single_node():
    """Tests the solver function on a single node tree."""
    t = TreeNode(10)
    # When solver is called on a single node, it recursively calls solver on None for left/right.
    # solver(None) returns (True, INT_MAX, INT_MIN, 0)
    # For the node (10):
    # is_left_valid=True, min_left=INT_MAX, max_left=INT_MIN, sum_left=0
    # is_right_valid=True, min_right=INT_MAX, max_right=INT_MIN, sum_right=0
    # Check: max_left < node.val < min_right => INT_MIN < 10 < INT_MAX (True)
    # total_sum = 0 + 0 + 10 = 10
    # ans = max(0, 10) = 10
    # returns (True, min(INT_MAX, 10), max(INT_MIN, 10), 10) -> (True, 10, 10, 10)
    
    is_valid, min_val, max_val, total_sum = solver(t)
    assert is_valid is True
    assert min_val == 10
    assert max_val == 10
    assert total_sum == 10

def test_solver_single_node_zero():
    """Tests the solver function on a single node with value 0."""
    t = TreeNode(0)
    is_valid, min_val, max_val, total_sum = solver(t)
    assert is_valid is True
    assert min_val == 0
    assert max_val == 0
    assert total_sum == 0

def test_solver_empty_tree():
    """Tests the solver function on an empty tree (root is None)."""
    # solver(None) returns (True, INT_MAX, INT_MIN, 0)
    is_valid, min_val, max_val, total_sum = solver(None)
    assert is_valid is True
    assert min_val == INT_MAX
    assert max_val == INT_MIN
    assert total_sum == 0

def test_solver_bst_example_t1():
    """Tests the solver function with the structure from doctest t1."""
    # t1 = TreeNode(4)
    # t1.left = TreeNode(3)
    # t1.left.left = TreeNode(1)
    # t1.left.right = TreeNode(2)
    t1 = TreeNode(4)
    t1.left = TreeNode(3)
    t1.left.left = TreeNode(1)
    t1.left.right = TreeNode(2)

    # Expected result from doctest: print(solver(t1)) -> 1
    is_valid, min_val, max_val, total_sum = solver(t1)
    assert is_valid is True
    assert total_sum == 1

def test_max_sum_bst_example_t1():
    """Tests max_sum_bst with the structure from doctest t1, expecting 2."""
    # t1 = TreeNode(4)
    # t1.left = TreeNode(3)
    # t1.left.left = TreeNode(1)
    # t1.left.right = TreeNode(2)
    root = TreeNode(4)
    root.left = TreeNode(3)
    root.left.left = TreeNode(1)
    root.left.right = TreeNode(2)
    
    # Expected result from doctest: print(max_sum_bst(t1)) -> 2
    result = max_sum_bst(root)
    assert result == 2

def test_max_sum_bst_example_t2():
    """Tests max_sum_bst with the structure from doctest t2, expecting 0."""
    # t2 = TreeNode(-4)
    # t2.left = TreeNode(-2)
    # t2.right = TreeNode(-5)
    root = TreeNode(-4)
    root.left = TreeNode(-2)
    root.right = TreeNode(-5)
    
    # Expected result from doctest:

# --- New tests from Iteration 2 ---
from __future__ import annotations
from dataclasses import dataclass
import sys
import pytest
from unittest.mock import patch
from source_module import *

def test_max_sum_bst_doctest_t1():
    """
    Test case derived directly from the doctest for t1:
    t1 = TreeNode(4), t1.left = TreeNode(3), t1.left.left = TreeNode(1), t1.left.right = TreeNode(2)
    Expected result: 2
    """
    t1 = TreeNode(4)
    t1.left = TreeNode(3)
    t1.left.left = TreeNode(1)
    t1.left.right = TreeNode(2)
    assert max_sum_bst(t1) == 2

def test_max_sum_bst_doctest_t2():
    """
    Test case derived directly from the doctest for t2:
    t2 = TreeNode(-4), t2.left = TreeNode(-2), t2.right = TreeNode(-5)
    Expected result: 0
    """
    t2 = TreeNode(-4)
    t2.left = TreeNode(-2)
    t2.right = TreeNode(-5)
    assert max_sum_bst(t2) == 0

def test_max_sum_bst_doctest_t3():
    """
    Test case derived directly from the doctest for t3:
    t3 = TreeNode(1), t3.left = TreeNode(4), t3.left.left = TreeNode(2), t3.left.right = TreeNode(4)
    t3.right = TreeNode(3), t3.right.left = TreeNode(2), t3.right.right = TreeNode(5), t3.right.right.left = TreeNode(4), t3.right.right.right = TreeNode(6)
    Expected result: 20
    """
    t3 = TreeNode(1)
    t3.left = TreeNode(4)
    t3.left.left = TreeNode(2)
    t3.left.right = TreeNode(4)
    t3.right = TreeNode(3)
    t3.right.left = TreeNode(2)
    t3.right.right = TreeNode(5)
    t3.right.right.left = TreeNode(4)
    t3.right.right.right = TreeNode(6)
    assert max_sum_bst(t3) == 20

def test_max_sum_bst_empty_tree():
    """
    Test case for an empty tree (root is None).
    The initial ans is 0, and solver(None) returns (True, INT_MAX, INT_MIN, 0).
    max_sum_bst should return the initial ans, which is 0.
    """
    assert max_sum_bst(None) == 0

def test_max_sum_bst_single_node_positive():
    """
    Test case for a single node tree with a positive value.
    The BST is the tree itself. The sum should be the node's value.
    """
    t = TreeNode(10)
    assert max_sum_bst(t) == 10

def test_max_sum_bst_single_node_negative():
    """
    Test case for a single node tree with a negative value.
    The BST is the tree itself. The sum should be the node's value,
    as the initial ans is 0, and max(0, negative_value) is 0 if the logic
    is strictly followed, but the solver updates ans.
    Let's trace: solver(t) -> returns (True, min(INT_MAX, val), max(INT_MIN, val), val).
    ans = max(0, val).
    """
    t = TreeNode(-5)
    # The solver updates ans = max(0, -5) = 0.
    assert max_sum_bst(t) == 0

def test_max_sum_bst_bst_with_negative_root():
    """
    Test case for a tree that is a valid BST but has a negative root,
    and no larger BST sum exists.
    """
    t = TreeNode(-10)
    t.left = TreeNode(-20)
    t.right = TreeNode(-30)
    # Subtree sums: -20, -30, -10, (-20