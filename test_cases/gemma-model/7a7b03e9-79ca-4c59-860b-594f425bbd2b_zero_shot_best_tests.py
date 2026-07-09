import pytest
from source_module import Solution

# Helper class definition for TreeNode as it is used in the source code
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

    def test_delete_node_key_is_root_with_right_child(self):
        """Tests deleting the root node when it has only a right child."""
        solution = Solution()
        # Tree: 10 (root) -> right: 20
        root = TreeNode(10, right=TreeNode(20))
        key = 10
        # Expected result: 20
        result = solution.delete_node(root, key)
        assert result is TreeNode(20)
        assert result.val == 20
        assert result.left is None
        assert result.right is None

    def test_delete_node_key_is_root_with_left_child(self):
        """Tests deleting the root node when it has only a left child."""
        solution = Solution()
        # Tree: 10 (root) -> left: 5
        root = TreeNode(10, left=TreeNode(5))
        key = 10
        # Expected result: 5
        result = solution.delete_node(root, key)
        assert result is TreeNode(5)
        assert result.val == 5
        assert result.left is None
        assert result.right is None

    def test_delete_node_key_is_root_with_both_children(self):
        """Tests deleting the root node when it has both left and right children."""
        solution = Solution()
        # Tree: 10 (root), left: 5, right: 15
        root = TreeNode(10, left=TreeNode(5), right=TreeNode(15))
        key = 10
        # Expected result: The replacement node (in this implementation, it returns root.left after finding the rightmost leaf)
        # The logic: find rightmost leaf of left subtree (5), attach root.right (15) to it, return root.left (5)
        # Resulting structure should be: 5 -> right: 15
        result = solution.delete_node(root, key)
        assert result is TreeNode(5)
        assert result.val == 5
        assert result.left is None
        assert result.right is TreeNode(15)
        assert result.right.val == 15

    def test_delete_node_key_is_in_left_subtree_and_rebalances(self):
        """Tests deleting a node in the left subtree, ensuring correct return path."""
        solution = Solution()
        # Tree: 10 (root), left: 5, left.left: 3
        root = TreeNode(10, left=TreeNode(5, left=TreeNode(3)))
        key = 5
        # Expected result: 3 (since 5 has no right child, it returns root.left, which is 3)
        result = solution.delete_node(root, key)
        assert result is TreeNode(3)
        assert result.val == 3
        assert result.left is None
        assert result.right is None

    def test_delete_node_key_is_in_right_subtree_and_rebalances(self):
        """Tests deleting a node in the right subtree, ensuring correct return path."""
        solution = Solution()
        # Tree: 10 (root), right: 15, right.right: 20
        root = TreeNode(10, right=TreeNode(15, right=TreeNode(20)))
        key = 15
        # Expected result: 20 (since 15 has no left child, it returns root.right, which is 20)
        result = solution.delete_node(root, key)
        assert result is TreeNode(20)
        assert result.val == 20