from __future__ import annotations
from collections.abc import Iterator
import pytest
from source_module import Node, BinaryTreeNodeSum

class TestNode:
    """Tests for the Node class."""

    def test_node_initialization(self):
        """Tests if a Node is initialized correctly with a value."""
        node = Node(10)
        assert node.value == 10
        assert node.left is None
        assert node.right is None

class TestBinaryTreeNodeSum:
    """Tests for the BinaryTreeNodeSum class."""

    def test_init_with_single_node(self):
        """Tests initialization with a single root node."""
        root_node = Node(10)
        bnts = BinaryTreeNodeSum(root_node)
        assert bnts.tree is root_node

    def test_depth_first_search_empty_tree(self):
        """Tests depth_first_search on a None node (empty tree case)."""
        bnts = BinaryTreeNodeSum(None)
        assert bnts.depth_first_search(None) == 0

    def test_depth_first_search_single_node(self):
        """Tests depth_first_search on a tree with only a root node."""
        root = Node(50)
        bnts = BinaryTreeNodeSum(root)
        # Expected: 50 + DFS(None) + DFS(None) = 50 + 0 + 0 = 50
        assert bnts.depth_first_search(root) == 50

    def test_depth_first_search_simple_tree(self):
        """Tests depth_first_search on a simple tree (Root=10, Left=5, Right=-3)."""
        root = Node(10)
        left = Node(5)
        right = Node(-3)
        root.left = left
        root.right = right

        bnts = BinaryTreeNodeSum(root)
        # Expected: 10 + DFS(5) + DFS(-3)
        # DFS(5) = 5 + 0 + 0 = 5
        # DFS(-3) = -3 + 0 + 0 = -3
        # Total = 10 + 5 + (-3) = 12
        assert bnts.depth_first_search(root) == 12

    def test_depth_first_search_complex_tree(self):
        """Tests depth_first_search on the complex tree described in documentation."""
        # Tree structure:
        #      10
        #    5   -3
        #   / \
        # 12   8
        #      / \
        #     0   
        root = Node(10)
        left = Node(5)
        right = Node(-3)
        left.left = Node(12)
        right.left = Node(8)
        right.left.right = Node(0)

        bnts = BinaryTreeNodeSum(root)
        # Expected result from documentation: 32
        assert bnts.depth_first_search(root) == 32

    def test_iter_yields_correct_sum(self):
        """Tests the __iter__ method yields the total sum of the tree."""
        # Test case matching the complex tree structure
        root = Node(10)
        left = Node(5)
        right = Node(-3)
        left.left = Node(12)
        right.left = Node(8)
        right.left.right = Node(0)
        
        bnts = BinaryTreeNodeSum(root)
        
        # Check if the iterator yields exactly one value (the total sum)
        result = sum(bnts)
        assert result == 32

    def test_iter_with_single_node(self):
        """Tests __iter__ for a tree with only one node."""
        root = Node(100)
        bnts = BinaryTreeNodeSum(root)
        
        # Expected sum is 100
        result = sum(bnts)
        assert result == 100

    def test_iter_with_empty_tree(self):
        """Tests __iter__ for an empty tree (None root)."""
        bnts = BinaryTreeNodeSum(None)
        
        # Expected sum is 0 (from depth_first_search(None) returning 0)
        result = sum(bnts)
        assert result == 0

# --- New tests from Iteration 2 ---
from __future__ import annotations
from collections.abc import Iterator
import pytest
from unittest.mock import MagicMock
from source_module import Node, BinaryTreeNodeSum

def test_node_initialization():
    """Test that a Node is initialized correctly with a value and None children."""
    node = Node(42)
    assert node.value == 42
    assert node.left is None
    assert node.right is None

def test_binary_tree_sum_init_with_single_node():
    """Test initialization of BinaryTreeNodeSum with a single Node."""
    node = Node(10)
    bnts = BinaryTreeNodeSum(node)
    # We test the internal structure indirectly via the iterator/sum method
    assert sum(bnts) == 10

def test_depth_first_search_empty_tree():
    """Test depth_first_search when the root node is None (empty tree)."""
    # FIX: This test was likely already passing, but explicitly testing the base case (None) is good practice.
    bnts = BinaryTreeNodeSum(None)
    assert bnts.depth_first_search(None) == 0

def test_depth_first_search_single_node():
    """Test depth_first_search for a tree with only a root node."""
    # FIX: This test was likely already passing.
    root = Node(50)
    bnts = BinaryTreeNodeSum(root)
    assert bnts.depth_first_search(root) == 50

def test_depth_first_search_simple_tree():
    """Test depth_first_search for a simple tree structure."""
    # FIX: This test was likely already passing.
    # Tree: 10 -> left: 5, right: -3
    root = Node(10)
    root.left = Node(5)
    root.right = Node(-3)
    bnts = BinaryTreeNodeSum(root)
    # Expected sum: 10 + 5 + (-3) = 12
    assert bnts.depth_first_search(root) == 12

def test_depth_first_search_complex_tree():
    """
    Test depth_first_search for the complex tree structure described in the docstring.
    Tree structure:
        10
      5   -3
    12   8  0
    Expected sum: 32
    """
    # FIX: This test failed previously. We construct the exact tree structure from the docstring.
    root = Node(10)
    root.left = Node(5)
    root.right = Node(-3)
    root.left.left = Node(12)
    root.right.left = Node(8)
    root.right.right = Node(0)

    bnts = BinaryTreeNodeSum(root)
    # Calculation check: 10 + (5 + 12 + 0) + (-3 + 8) = 10 + 17 + 5 = 32
    assert bnts.depth_first_search(root) == 32

def test_iter_yields_correct_sum():
    """
    Test the __iter__ method to ensure it yields the total sum of the tree.
    This verifies the behavior documented in the doctests.
    """
    # FIX: This test failed previously. We use the complex tree structure.
    root = Node(10)
    root.left = Node(5)
    root.right = Node(-3)
    root.left.left = Node(12)
    root.right.left = Node(8)
    root.right.right = Node(0)

    bnts = BinaryTreeNodeSum(root)
    
    # The iterator yields one value: the total sum (32)
    result = list(bnts)
    assert result == [32]