import pytest
from source_module import Node, inorder, inorder_rec

def test_node_initialization():
    """Test the __init__ method of the Node class."""
    node = Node(10)
    assert node.val == 10
    assert node.left is None
    assert node.right is None

    node_with_children = Node(20, left=Node(5), right=Node(25))
    assert node_with_children.val == 20
    assert node_with_children.left.val == 5
    assert node_with_children.right.val == 25

def test_inorder_empty_tree():
    """Test inorder traversal on an empty tree (root is None)."""
    root = None
    expected = []
    assert inorder(root) == expected

def test_inorder_single_node():
    """Test inorder traversal on a tree with only a root node."""
    root = Node(42)
    expected = [42]
    assert inorder(root) == expected

def test_inorder_simple_tree():
    """Test inorder traversal on a simple tree structure."""
    #      1
    #     / \
    #    2   3
    root = Node(1, Node(2), Node(3))
    expected = [2, 1, 3]
    assert inorder(root) == expected

def test_inorder_complex_tree():
    """Test inorder traversal on a more complex tree structure."""
    #       10
    #      /  \
    #     5    15
    #    / \
    #   2   7
    root = Node(10, Node(5, Node(2), Node(7)), Node(15))
    expected = [2, 5, 7, 10, 15]
    assert inorder(root) == expected

def test_inorder_recursive_empty_tree():
    """Test inorder_rec traversal on an empty tree."""
    root = None
    expected = []
    assert inorder_rec(root) == expected

def test_inorder_recursive_single_node():
    """Test inorder_rec traversal on a tree with only a root node."""
    root = Node(99)
    expected = [99]
    assert inorder_rec(root) == expected

def test_inorder_recursive_simple_tree():
    """Test inorder_rec traversal on a simple tree structure."""
    #      1
    #     / \
    #    2   3
    root = Node(1, Node(2), Node(3))
    expected = [2, 1, 3]
    assert inorder_rec(root) == expected

def test_inorder_recursive_complex_tree():
    """Test inorder_rec traversal on a more complex tree structure."""
    #       10
    #      /  \
    #     5    15
    #    / \
    #   2   7
    root = Node(10, Node(5, Node(2), Node(7)), Node(15))
    expected = [2, 5, 7, 10, 15]
    assert inorder_rec(root) == expected