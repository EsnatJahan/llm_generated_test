import pytest
from source_module import Node, preorder, preorder_rec

def test_node_initialization():
    """Test the initialization of the Node class."""
    node = Node(10)
    assert node.val == 10
    assert node.left is None
    assert node.right is None

    node_with_children = Node(20, left=Node(5), right=Node(25))
    assert node_with_children.val == 20
    assert node_with_children.left.val == 5
    assert node_with_children.right.val == 25

def test_preorder_empty_tree():
    """Test preorder traversal on an empty tree (root is None)."""
    root = None
    expected = []
    assert preorder(root) == expected

def test_preorder_single_node():
    """Test preorder traversal on a tree with only a root node."""
    root = Node(10)
    expected = [10]
    assert preorder(root) == expected

def test_preorder_simple_tree():
    """Test preorder traversal on a simple tree structure."""
    #      1
    #     / \
    #    2   3
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    expected = [1, 2, 3]
    assert preorder(root) == expected

def test_preorder_complex_tree():
    """Test preorder traversal on a more complex tree structure."""
    #        1
    #       / \
    #      2   3
    #     / \
    #    4   5
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    expected = [1, 2, 4, 5, 3]
    assert preorder(root) == expected

def test_preorder_empty_left_subtree():
    """Test preorder traversal where the left child is None."""
    #      1
    #     /
    #    2
    #     \
    #      3
    root = Node(1)
    root.left = Node(2)
    root.left.right = Node(3)
    root.right = None
    expected = [1, 2, 3]
    assert preorder(root) == expected

def test_preorder_empty_right_subtree():
    """Test preorder traversal where the right child is None."""
    #      1
    #     \
    #      2
    #     /
    #    3
    root = Node(1)
    root.right = Node(2)
    root.right.left = Node(3)
    root.left = None
    expected = [1, 2, 3]
    assert preorder(root) == expected

def test_preorder_recursive_empty_tree():
    """Test preorder_rec traversal on an empty tree."""
    root = None
    expected = []
    assert preorder_rec(root) == expected

def test_preorder_recursive_single_node():
    """Test preorder_rec traversal on a tree with only a root node."""
    root = Node(100)
    expected = [100]
    assert preorder_rec(root) == expected

def test_preorder_recursive_simple_tree():
    """Test preorder_rec traversal on a simple tree structure."""
    #      1
    #     / \
    #    2   3
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    expected = [1, 2, 3]
    assert preorder_rec(root) == expected

def test_preorder_recursive_complex_tree():
    """Test preorder_rec traversal on a complex tree structure."""
    #        1
    #       / \
    #      2   3
    #     / \
    #    4   5
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    expected = [1, 2, 4, 5, 3]