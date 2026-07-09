from __future__ import annotations
import pytest
from source_module import BinaryTreePathSum, Node

class TestBinaryTreePathSum:
    """Tests for the BinaryTreePathSum class."""

    def test_path_sum_empty_tree_target_zero(self):
        """Tests path_sum on a None node with target 0, expecting 0."""
        solver = BinaryTreePathSum()
        result = solver.path_sum(None, 0)
        assert result == 0

    def test_path_sum_none_node_any_target(self):
        """Tests path_sum on a None node with a non-zero target, expecting 0."""
        solver = BinaryTreePathSum()
        result = solver.path_sum(None, 5)
        assert result == 0

    def test_path_sum_tree_target_zero(self):
        """Tests path_sum on a tree where target is 0, expecting 0 based on documentation."""
        tree = Node(10)
        tree.left = Node(5)
        tree.right = Node(-3)
        tree.left.left = Node(3)
        tree.left.right = Node(2)
        tree.right.right = Node(11)
        tree.left.left.left = Node(3)
        tree.left.left.right = Node(-2)
        tree.left.right.right = Node(1)
        
        solver = BinaryTreePathSum()
        result = solver.path_sum(tree, 0)
        assert result == 0

    def test_path_sum_tree_target_eight(self):
        """Tests path_sum on the main example tree with target 8, expecting 3."""
        tree = Node(10)
        tree.left = Node(5)
        tree.right = Node(-3)
        tree.left.left = Node(3)
        tree.left.right = Node(2)
        tree.right.right = Node(11)
        tree.left.left.left = Node(3)
        tree.left.left.right = Node(-2)
        tree.left.right.right = Node(1)
        
        solver = BinaryTreePathSum()
        result = solver.path_sum(tree, 8)
        assert result == 3

    def test_path_sum_tree_target_seven(self):
        """Tests path_sum on the main example tree with target 7, expecting 2."""
        tree = Node(10)
        tree.left = Node(5)
        tree.right = Node(-3)
        tree.left.left = Node(3)
        tree.left.right = Node(2)
        tree.right.right = Node(11)
        tree.left.left.left = Node(3)
        tree.left.left.right = Node(-2)
        tree.left.right.right = Node(1)
        
        solver = BinaryTreePathSum()
        result = solver.path_sum(tree, 7)
        assert result == 2

    def test_path_sum_tree_with_duplicate_values_target_five(self):
        """Tests path_sum on a tree with duplicate values (tree2) with target 5, expecting 4."""
        tree2 = Node(0)
        tree2.left = Node(5)
        tree2.right = Node(5)
        
        solver = BinaryTreePathSum()
        result = solver.path_sum(tree2, 5)
        assert result == 4

    def test_path_sum_tree_with_negative_target(self):
        """Tests path_sum on tree2 with a negative target, expecting 0."""
        tree2 = Node(0)
        tree2.left = Node(5)
        tree2.right = Node(5)
        
        solver = BinaryTreePathSum()
        result = solver.path_sum(tree2, -1)
        assert result == 0

    def test_path_sum_tree_with_zero_target_tree2(self):
        """Tests path_sum on tree2 with target 0, expecting 1."""
        tree2 = Node(0)
        tree2.left = Node(5)
        tree2.right = Node(5)
        
        solver = BinaryTreePathSum()