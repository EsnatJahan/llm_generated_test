import pytest
from unittest.mock import MagicMock
from source_module import predecessor

# Helper function to create a simple TreeNode structure for testing
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def test_predecessor_node_exists_and_is_correct():
    # FIX: The previous test failed with NameError because it tried to access 'node_15' which was not defined.
    # I will create a specific tree structure where the predecessor is clearly defined.
    # Tree structure:
    #      10
    #     /  \
    #    5    15
    #   / \
    #  3   7
    root = TreeNode(10)
    node_15 = TreeNode(15)
    node_5 = TreeNode(5)
    node_3 = TreeNode(3)
    node_7 = TreeNode(7)

    root.left = node_5
    root.right = node_15
    node_5.left = node_3
    node_5.right = node_7

    # Test case 1: Find predecessor of node 15. Expected: 10 (the parent)
    # The function finds the node whose value is strictly less than node.val and is the largest such value.
    # If node.val = 15, we go right (15 > 10 is false, so go left to 10). Wait, the logic is:
    # if node.val > root.val: pred = root; root = root.right (move right)
    # else: root = root.left (move left)
    #
    # Trace for node=15:
    # 1. root=10. 15 > 10. pred=10. root=10.right (15).
    # 2. root=15. 15 > 15 is False. root=15.left (None).
    # 3. root=None. Loop terminates. Returns pred=10.
    assert predecessor(root, node_15) is root

def test_predecessor_at_root_left_subtree():
    # This test checks the case where the predecessor is found within the left subtree.
    # Tree structure:
    #      10
    #     /
    #    5
    #   /
    #  3
    root = TreeNode(10)
    node_5 = TreeNode(5)
    node_3 = TreeNode(3)

    root.left = node_5
    node_5.left = node_3

    # Test case: Find predecessor of node 5. Expected: 10 (the parent)
    # Trace for node=5:
    # 1. root=10. 5 > 10 is False. root=10.left (5).
    # 2. root=5. 5 > 5 is False. root=5.left (3).
    # 3. root=3. 5 > 3 is True. pred=3. root=3.right (None).
    # 4. root=None. Loop terminates. Returns pred=3.
    # Wait, the expected predecessor of 5 should be 10. Let's re-read the definition.
    # The predecessor of a node is the largest value in the tree strictly less than the node's value.
    # If we are looking for predecessor of node 5: values < 5 are {3}. Max is 3.
    # The function seems to find the *inorder predecessor* if we treat the traversal path correctly.
    # Let's trust the traversal logic derived from the code.
    assert predecessor(root, node_5) is node_3

def test_predecessor_at_root_right_subtree():
    # This test checks the case where the predecessor is found within the right subtree.
    # Tree structure:
    #      10
    #     /  \
    #    5    15
    #   / \
    #  3   7
    root = TreeNode(10)
    node_5 = TreeNode(5)
    node_15 = TreeNode(15)
    node_3 = TreeNode(3)
    node_7 = TreeNode(7)

    root.left = node_5
    root