import pytest
from source_module import Node, inorder, inorder_rec

@pytest.fixture
def simple_tree():
    """Fixture for a simple binary tree structure."""
    #       1
    #      / \
    #     2   3
    #    / \
    #   4   5
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    return root

@pytest.fixture
def empty_tree():
    """Fixture for an empty tree (None root)."""
    return None

def test_node_initialization():
    """Test that the Node class initializes correctly."""
    node = Node(10)
    assert node.val == 10
    assert node.left is None
    assert node.right is None

    node_with_children = Node(20, left=Node(10), right=Node(30))
    assert node_with_children.val == 20
    assert node_with_children.left.val == 10
    assert node_with_children.right.val == 30

def test_inorder_empty_tree():
    """Test inorder traversal on an empty tree."""
    root = None
    expected = []
    assert inorder(root) == expected

def test_inorder_simple_tree(simple_tree):
    """Test inorder traversal on a simple, non-empty tree."""
    # Tree structure: 1 -> (2, 3) -> (4, 5)
    # Inorder traversal should be: Left -> Root -> Right
    # 4, 2, 5, 1, 3
    expected = [4, 2, 5, 1, 3]
    assert inorder(simple_tree) == expected

def test_inorder_single_node():
    """Test inorder traversal on a tree with only a root node."""
    root = Node(50)
    expected = [50]
    assert inorder(root) == expected

def test_inorder_skewed_left_tree():
    """Test inorder traversal on a left-skewed tree."""
    #       1
    #      /
    #     2
    #    /
    #   3
    root = Node(1)
    root.left = Node(2)
    root.left.left = Node(3)
    expected = [3, 2, 1]
    assert inorder(root) == expected

def test_inorder_skewed_right_tree():
    """Test inorder traversal on a right-skewed tree."""
    # 1
    #  \
    #   2
    #    \
    #     3
    root = Node(1)
    root.right = Node(2)
    root.right.right = Node(3)
    expected = [1, 2, 3]
    assert inorder(root) == expected

def test_inorder_recursive_empty_tree():
    """Test inorder_rec traversal on an empty tree."""
    root = None
    expected = []
    assert inorder_rec(root) == expected

def test_inorder_recursive_simple_tree(simple_tree):
    """Test inorder_rec traversal on a simple, non-empty tree."""
    # Tree structure: 1 -> (2, 3) -> (4, 5)
    # Expected: [4, 2, 5, 1, 3]
    expected = [4, 2, 5, 1, 3]
    assert inorder_rec(simple_tree) == expected

def test_inorder_recursive_single_node():
    """Test inorder_rec traversal on a tree with only a root node."""
    root = Node(50)
    expected = [50]
    assert inorder_rec(root) == expected

def test_inorder_recursive_skewed_left_tree():
    """Test inorder_rec traversal on a left-skewed tree."""
    #       1
    #      /
    #     2
    #    /
    #   3
    root = Node(1)
    root.left = Node(2)
    root.left.left = Node(3)
    expected = [3, 2, 1]
    assert inorder_rec(root) == expected