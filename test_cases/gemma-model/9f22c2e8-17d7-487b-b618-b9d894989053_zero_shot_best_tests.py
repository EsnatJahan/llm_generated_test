import pytest
from source_module import predecessor

# Helper class definition for testing purposes, as the source code implies a tree structure
class Node:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def test_predecessor_node_exists_in_right_subtree():
    """
    Tests finding the predecessor when the node to find is in the right subtree
    of the current root.
    """
    # Tree structure:
    #      10
    #     /  \
    #    5    15
    #   / \
    #  3   7
    root = Node(10)
    root.left = Node(5)
    root.right = Node(15)
    root.left.left = Node(3)
    root.left.right = Node(7)

    # Test case: Find predecessor of 15. Expected: 10
    node_to_find = root.right
    result = predecessor(root, node_to_find)
    assert result.val == 10

def test_predecessor_node_exists_in_left_subtree_and_is_left_child():
    """
    Tests finding the predecessor when the node to find is in the left subtree
    and the predecessor is found by traversing left repeatedly.
    """
    # Tree structure:
    #      10
    #     /  \
    #    5    15
    #   / \
    #  3   8
    root = Node(10)
    root.left = Node(5)
    root.right = Node(15)
    root.left.left = Node(3)
    root.left.right = Node(8)

    # Test case: Find predecessor of 8. Expected: 5
    node_to_find = root.left.right
    result = predecessor(root, node_to_find)
    assert result.val == 5

def test_predecessor_node_is_immediate_left_child():
    """
    Tests finding the predecessor when the node to find is the immediate right child
    of the current root. The predecessor should be the root itself.
    """
    # Tree structure:
    #      10
    #     /  \
    #    5    15
    root = Node(10)
    root.left = Node(5)
    root.right = Node(15)

    # Test case: Find predecessor of 15. Expected: 10
    node_to_find = root.right
    result = predecessor(root, node_to_find)
    assert result.val == 10

def test_predecessor_in_skewed_left_tree():
    """
    Tests a skewed tree structure where the predecessor is found by traversing
    down the left path.
    """
    # Tree structure:
    #      10
    #     /
    #    5
    #   /
    #  3
    root = Node(10)
    root.left = Node(5)
    root.left.left = Node(3)

    # Test case: Find predecessor of 5. Expected: 3
    node_to_find = root.left
    result = predecessor(root, node_to_find)
    assert result.val == 3

def test_predecessor_in_skewed_right_tree():
    """
    Tests a skewed tree structure where the predecessor is found by traversing
    down the right path.
    """
    # Tree structure:
    #      10
    #     \
    #      15
    #       \
    #        20
    root = Node(10)
    root.right = Node(15)
    root.right.right = Node(20)

    # Test case: Find predecessor of 20. Expected: 15
    node_to_find = root.right.right
    result = predecessor(root, node_to_find)
    assert result.val == 15

def test_predecessor_when_node_is_root():
    """
    Tests the case where the node to find is the root itself.
    The predecessor should be the largest value in the left subtree.
    """
    # Tree structure:
    #      1