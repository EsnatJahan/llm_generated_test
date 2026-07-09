import pytest
from source_module import Node, preorder, preorder_rec

def test_node_initialization_with_values():
    """Test the __init__ method of the Node class with basic values."""
    node = Node(10)
    assert node.val == 10
    assert node.left is None
    assert node.right is None

def test_node_initialization_with_children():
    """Test the __init__ method of the Node class with left and right children."""
    left_node = Node(5)
    right_node = Node(15)
    root = Node(10, left=left_node, right=right_node)
    assert root.val == 10
    assert root.left is left_node
    assert root.right is right_node
    assert left_node.val == 5
    assert right_node.val == 15

def test_preorder_empty_tree():
    """Test the preorder function on an empty tree (root is None)."""
    root = None
    expected = []
    assert preorder(root) == expected

def test_preorder_single_node():
    """Test the preorder function on a tree with only a root node."""
    root = Node(42)
    expected = [42]
    assert preorder(root) == expected

def test_preorder_simple_tree():
    """Test the preorder function on a simple tree structure."""
    #       1
    #      / \
    #     2   3
    root = Node(1, Node(2), Node(3))
    # Preorder (Root, Left, Right): 1, 2, 3
    expected = [1, 2, 3]
    assert preorder(root) == expected

def test_preorder_complex_tree():
    """Test the preorder function on a more complex tree structure."""
    #       1
    #      / \
    #     2   3
    #    / \
    #   4   5
    root = Node(1,
                Node(2, Node(4), Node(5)),
                Node(3))
    # Preorder (Root, Left, Right): 1, 2, 4, 5, 3
    expected = [1, 2, 4, 5, 3]
    assert preorder(root) == expected

def test_preorder_with_none_children():
    """Test the preorder function where some nodes have only one child."""
    #       1
    #      / \
    #     2   3
    #    /
    #   4
    root = Node(1,
                Node(2, Node(4)),
                Node(3))
    # Preorder (Root, Left, Right): 1, 2, 4, 3
    expected = [1, 2, 4, 3]
    assert preorder(root) == expected

def test_preorder_recursive_empty_tree():
    """Test the preorder_rec function on an empty tree."""
    root = None
    expected = []
    assert preorder_rec(root) == expected

def test_preorder_recursive_single_node():
    """Test the preorder_rec function on a tree with only a root node."""
    root = Node(99)
    expected = [99]
    assert preorder_rec(root) == expected

def test_preorder_recursive_simple_tree():
    """Test the preorder_rec function on a simple tree structure."""
    #       1
    #      / \
    #     2   3
    root = Node(1, Node(2), Node(3))
    # Preorder (Root, Left, Right): 1, 2, 3
    expected = [1, 2, 3]
    assert preorder_rec(root) == expected

def test_preorder_recursive_complex_tree():
    """Test the preorder_rec function on a complex tree structure."""
    #       1
    #      / \
    #     2   3
    #    / \
    #   4   5
    root = Node(1,
                Node(2, Node(4), Node(5)),
                Node(3))
    # Preorder (Root, Left, Right): 1, 2, 4, 5, 3
    expected = [1, 2, 4, 5, 3]