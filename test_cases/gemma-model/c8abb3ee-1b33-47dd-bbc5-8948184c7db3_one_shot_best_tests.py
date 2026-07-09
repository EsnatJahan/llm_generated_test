import pytest
from source_module import Node, postorder, postorder_rec

@pytest.fixture
def simple_tree():
    """Fixture for a simple tree structure."""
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

def test_postorder_empty_tree(empty_tree):
    """Test postorder traversal on an empty tree."""
    # postorder returns a list
    assert postorder(empty_tree) == []

def test_postorder_simple_tree(simple_tree):
    """Test postorder traversal on a simple tree structure."""
    # Tree structure:
    #       1
    #      / \
    #     2   3
    #    / \
    #   4   5
    # Expected postorder (Left, Right, Root): 4, 5, 2, 3, 1
    expected = [4, 5, 2, 3, 1]
    assert postorder(simple_tree) == expected

def test_postorder_single_node():
    """Test postorder traversal on a tree with only a root node."""
    root = Node(42)
    assert postorder(root) == [42]

def test_postorder_skewed_left():
    """Test postorder traversal on a skewed left tree."""
    #       1
    #      /
    #     2
    #    /
    #   3
    root = Node(1)
    root.left = Node(2)
    root.left.left = Node(3)
    # Expected postorder: 3, 2, 1
    assert postorder(root) == [3, 2, 1]

def test_postorder_skewed_right():
    """Test postorder traversal on a skewed right tree."""
    #       1
    #        \
    #         2
    #        /
    #       3
    root = Node(1)
    root.right = Node(2)
    root.right.left = Node(3)
    # Expected postorder: 3, 2, 1
    assert postorder(root) == [3, 2, 1]

def test_postorder_recursive_simple_tree(simple_tree):
    """Test postorder traversal using the recursive implementation on a simple tree."""
    # Expected postorder: 4, 5, 2, 3, 1
    expected = [4, 5, 2, 3, 1]
    assert postorder_rec(simple_tree) == expected

def test_postorder_recursive_empty_tree(empty_tree):
    """Test postorder traversal using the recursive implementation on an empty tree."""
    assert postorder_rec(empty_tree) == []

def test_postorder_recursive_single_node():
    """Test postorder traversal using the recursive implementation on a single node tree."""
    root = Node(99)
    assert postorder_rec(root) == [99]

def test_postorder_recursive_skewed_left(simple_tree):
    """Test postorder traversal using the recursive implementation on a skewed left tree."""
    # Expected postorder: 3, 2, 1
    expected = [3, 2, 1]
    assert postorder_rec(simple_tree) == expected

def test_postorder_recursive_skewed_right():
    """Test postorder traversal using the recursive implementation on a skewed right tree."""
    #       1
    #        \
    #         2
    #        /
    #       3
    root = Node(1)
    root.right = Node(2)
    root.right.left = Node(3)
    # Expected postorder: 3, 2, 1

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import Node, postorder, postorder_rec

# FIX: Test the postorder function with a more complex, balanced tree structure to ensure correctness beyond simple cases.
def test_postorder_balanced_tree():
    """Tests the postorder traversal on a balanced binary tree."""
    # Tree structure:
    #      1
    #     / \
    #    2   3
    #   / \
    #  4   5
    root = Node(1, Node(2, Node(4), Node(5)), Node(3))
    # Expected postorder: Left -> Right -> Root
    # Left subtree (2): 4, 5, 2
    # Right subtree (3): 3
    # Final: 4, 5, 2, 3, 1
    expected = [4, 5, 2, 3, 1]
    assert postorder(root) == expected

# FIX: Test the postorder function with a tree containing only one node (boundary condition).
def test_postorder_single_node():
    """Tests the postorder traversal on a tree with only a root node."""
    root = Node(42)
    expected = [42]
    assert postorder(root) == expected

# FIX: Test the postorder function with a tree containing only a root node with left child (boundary condition).
def test_postorder_single_node_left_child():
    """Tests the postorder traversal on a tree with only a root and left child."""
    root = Node(10, Node(5))
    # Expected: Left (5), Root (10) -> [5, 10]
    expected = [5, 10]
    assert postorder(root) == expected

# FIX: Test the postorder function with a tree containing only a root node with right child (boundary condition).
def test_postorder_single_node_right_child():
    """Tests the postorder traversal on a tree with only a root and right child."""
    root = Node(10, None, Node(5))
    # Expected: Right (5), Root (10) -> [5, 10]
    expected = [5, 10]
    assert postorder(root) == expected

# FIX: Test the postorder function with a completely empty tree (edge case already partially covered, ensuring robustness).
def test_postorder_empty_tree():
    """Tests the postorder traversal on an empty tree (root is None)."""
    root = None
    expected = []
    assert postorder(root) == expected

# FIX: Test the postorder function with a skewed tree leaning heavily to the left (edge case).
def test_postorder_skewed_left():
    """Tests the postorder traversal on a skewed tree leaning heavily to the left."""
    # Tree structure: 1 -> 2 -> 3 -> 4 (Left skewed)
    #     1
    #    /
    #   2
    #  /
    # 3
    # /
    # 4
    root = Node(1, Node(2, Node(3, Node(4))), None)
    # Expected: 4, 3, 2, 1
    expected = [4, 3, 2, 1]
    assert postorder(root) == expected

# FIX: Test the postorder function with a skewed tree leaning heavily to the right (edge case).
def test_postorder_skewed_right():
    """Tests the postorder traversal on a skewed tree leaning heavily to the right."""
    # Tree structure: 1 -> 2 -> 3 -> 4 (Right skewed)
    #     1
    #      \
    #       2
    #        \
    #         3
    #          \
    #           4
    root = Node(1, None, Node(2, None, Node(3, None, Node(4))))
    # Expected: 4, 3, 2, 1
    expected = [4, 3, 2, 1]
    assert postorder(root) == expected

# FIX: Test the recursive implementation (postorder_rec) with a complex tree to ensure it matches the iterative version.
def test_postorder_recursive_complex_tree():
    """Tests the recursive postorder traversal on a complex tree."""
    # Tree structure:
    #       1
    #      / \
    #     2