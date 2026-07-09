import pytest
from source_module import Node, postorder, postorder_rec

def test_node_initialization():
    """Test the __init__ method of the Node class."""
    node = Node(10)
    assert node.val == 10
    assert node.left is None
    assert node.right is None

    node_with_children = Node(20, left=Node(5), right=Node(15))
    assert node_with_children.val == 20
    assert node_with_children.left.val == 5
    assert node_with_children.right.val == 15

def test_postorder_empty_tree():
    """Test postorder traversal on an empty tree (root is None)."""
    root = None
    expected = []
    assert postorder(root) == expected

def test_postorder_single_node():
    """Test postorder traversal on a tree with a single node."""
    root = Node(42)
    expected = [42]
    assert postorder(root) == expected

def test_postorder_simple_tree():
    """Test postorder traversal on a simple tree structure."""
    #      1
    #     / \
    #    2   3
    root = Node(1, Node(2), Node(3))
    # Expected postorder: Left (2), Right (3), Root (1) -> [2, 3, 1]
    expected = [2, 3, 1]
    assert postorder(root) == expected

def test_postorder_complex_tree():
    """Test postorder traversal on a more complex tree structure."""
    #        1
    #       / \
    #      2   3
    #     / \
    #    4   5
    root = Node(1,
                Node(2, Node(4), Node(5)),
                Node(3))
    # Expected postorder: Left subtree (4, 5, 2), Right subtree (3), Root (1) -> [4, 5, 2, 3, 1]
    expected = [4, 5, 2, 3, 1]
    assert postorder(root) == expected

def test_postorder_empty_left_right():
    """Test postorder traversal on a tree where some nodes have only one child."""
    #      1
    #     / \
    #    2   3
    #       /
    #      4
    root = Node(1,
                Node(2),
                Node(3, Node(4)))
    # Expected postorder: Left subtree (2), Right subtree (4, 3), Root (1) -> [2, 4, 3, 1]
    expected = [2, 4, 3, 1]
    assert postorder(root) == expected

def test_postorder_recursive_empty_tree():
    """Test postorder_rec on an empty tree."""
    root = None
    expected = []
    assert postorder_rec(root) == expected

def test_postorder_recursive_single_node():
    """Test postorder_rec on a tree with a single node."""
    root = Node(99)
    expected = [99]
    assert postorder_rec(root) == expected

def test_postorder_recursive_simple_tree():
    """Test postorder_rec on a simple tree structure."""
    #      1
    #     / \
    #    2   3
    root = Node(1, Node(2), Node(3))
    # Expected postorder: Left (2), Right (3), Root (1) -> [2, 3, 1]
    expected = [2, 3, 1]
    assert postorder_rec(root) == expected

def test_postorder_recursive_complex_tree():
    """Test postorder_rec on a complex tree structure."""
    #        1
    #       / \
    #      2   3
    #     / \
    #    4   5
    root = Node(1,
                Node(2, Node(4), Node(5)),
                Node(3))
    # Expected postorder: [4, 5, 2, 3, 1]
    expected = [4, 5, 2, 3, 1]
    assert postorder_rec(root) == expected