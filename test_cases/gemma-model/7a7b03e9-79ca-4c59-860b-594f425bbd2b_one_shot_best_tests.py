import pytest
from source_module import Solution

# Definition for a binary tree node structure, necessary for testing
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class TestSolutionDeleteNode:
    """Tests for the delete_node method in the Solution class."""

    def test_delete_node_empty_tree(self):
        """Tests deleting a key from an empty tree."""
        solution = Solution()
        root = None
        key = 10
        result = solution.delete_node(root, key)
        assert result is None

    def test_delete_node_key_not_found(self):
        """Tests deleting a key that does not exist in the tree."""
        solution = Solution()
        # Tree: 5
        root = TreeNode(5)
        key = 99
        # Deleting 99 should return the original root unchanged
        result = solution.delete_node(root, key)
        assert result is root
        assert root.val == 5
        assert root.left is None
        assert root.right is None

    def test_delete_node_delete_root_with_right_child(self):
        """Tests deleting the root node when it has only a right child."""
        solution = Solution()
        # Tree: 5 -> 6
        root = TreeNode(5, right=TreeNode(6))
        key = 5
        # Expected result: 6
        result = solution.delete_node(root, key)
        assert result is TreeNode(6)
        assert result.val == 6
        assert result.left is None
        assert result.right is None

    def test_delete_node_delete_root_with_left_child(self):
        """Tests deleting the root node when it has only a left child."""
        solution = Solution()
        # Tree: 5 <- 3
        root = TreeNode(5, left=TreeNode(3))
        key = 5
        # Expected result: 3
        result = solution.delete_node(root, key)
        assert result is TreeNode(3)
        assert result.val == 3
        assert result.left is None
        assert result.right is None

    def test_delete_node_delete_leaf_node(self):
        """Tests deleting a leaf node."""
        solution = Solution()
        # Tree: 5 -> 3 (leaf)
        root = TreeNode(5, left=TreeNode(3))
        key = 3
        # Expected result: 5 (3 is deleted, 5's left becomes None)
        result = solution.delete_node(root, key)
        assert result is TreeNode(5)
        assert result.val == 5
        assert result.left is None
        assert result.right is None

    def test_delete_node_delete_node_with_two_children_and_no_left(self):
        """Tests deleting a node with only a right child (internal node case)."""
        solution = Solution()
        # Tree: 5 -> 6 -> 7
        root = TreeNode(5, right=TreeNode(6, right=TreeNode(7)))
        key = 6
        # Expected result: 5 -> 7
        result = solution.delete_node(root, key)
        assert result.val == 5
        assert result.left is None
        assert result.right.val == 7
        assert result.right.left is None
        assert result.right.right is None

    def test_delete_node_delete_node_with_two_children_and_left(self):
        """Tests deleting a node with only a left child (internal node case)."""
        solution = Solution()
        # Tree: 5 <- 3, 5 -> 6
        root = TreeNode(5, left=TreeNode(3), right=TreeNode(6))
        key = 5
        # Expected result: 3 (The right subtree rooted at 6 is attached to 3's right)
        # The example suggests: [5,2,6,null,4,null,7] for key=3 in [5,3,6,2,4,null,7]
        # Let's trace the logic for key=5:
        # root.val == key (5 == 5)
        # root.