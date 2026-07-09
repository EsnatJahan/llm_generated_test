from __future__ import annotations
import pytest
from source_module import Node, BinaryTreePathSum

class TestNode:
    """Tests for the Node class."""
    def test_node_initialization(self):
        """Test that a Node is initialized correctly with a value and None children."""
        node = Node(10)
        assert node.value == 10
        assert node.left is None
        assert node.right is None

class TestBinaryTreePathSum:
    """Tests for the BinaryTreePathSum class."""

    def test_initialization(self):
        """Test that BinaryTreePathSum initializes paths to 0."""
        solver = BinaryTreePathSum()
        assert solver.paths == 0

    def test_path_sum_empty_tree(self):
        """Test path_sum on a None node returns 0."""
        solver = BinaryTreePathSum()
        assert solver.path_sum(None, 0) == 0

    def test_path_sum_target_none_on_none_node(self):
        """Test path_sum on None node when target is None returns 0."""
        solver = BinaryTreePathSum()
        assert solver.path_sum(None) == 0

    def test_path_sum_target_none_on_non_none_node(self):
        """Test path_sum on a non-None node when target is None (should behave like no target set)."""
        tree = Node(5)
        solver = BinaryTreePathSum()
        # Since target is None, self.target remains unset (or whatever default state it has, but path_sum logic relies on it being set if target is provided)
        # Based on implementation: if target is None, self.target is NOT set inside path_sum.
        # depth_first_search will run, but path_sum logic seems flawed if target is None and we expect 0 paths unless the path sum equals the implicit target (which is undefined).
        # Let's trace: path_sum(Node(5), None) -> self.target is not set. DFS runs. path_sum(None) returns 0.
        # The implementation relies on self.target being set if target is provided. If target is None, it proceeds without setting self.target.
        # Since self.paths starts at 0, and no path sum will equal None (which is impossible), it should return 0 unless the path sum logic is flawed.
        # Given the structure, if target is None, it seems to count paths that sum to None, which is impossible.
        assert solver.path_sum(tree, target=None) == 0

    def test_path_sum_with_target_zero_on_empty_tree(self):
        """Test path_sum on None node with target 0 returns 0."""
        solver = BinaryTreePathSum()
        assert solver.path_sum(None, 0) == 0

    def test_path_sum_tree2_target_5(self):
        """Test the second tree with target 5."""
        tree2 = Node(0)
        tree2.left = Node(5)
        tree2.right = Node(5)
        solver = BinaryTreePathSum()
        # Expected: 4 paths (5, 5, 5, 5)
        assert solver.path_sum(tree2, 5) == 4

    def test_path_sum_tree2_target_negative_one(self):
        """Test the second tree with target -1."""
        tree2 = Node(0)
        tree2.left = Node(5)
        tree2.right = Node(5)
        solver = BinaryTreePathSum()
        # Expected: 0
        assert solver.path_sum(tree2, -1) == 0

    def test_path_sum_tree2_target_zero(self):
        """Test the second tree with target 0."""
        tree2 = Node(0)
        tree2.left = Node(5)
        tree2.right = Node(5)
        solver = BinaryTreePathSum()
        # Expected: 1 path (the root node 0 itself)
        assert solver.path_sum(tree2, 0) == 1

    def test_path_sum_example_tree_target_8(self):
        """Test the complex example tree with target 8."""
        # Tree structure:
        #       10
        #     /    \
        #    5