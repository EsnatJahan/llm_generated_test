import pytest
from source_module import is_symmetric, helper, is_symmetric_iterative

# Helper class definition for testing purposes, as the source code relies on a 'root' object
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def test_is_symmetric_empty_tree():
    """Test that an empty tree (root is None) is symmetric."""
    root = None
    assert is_symmetric(root) is True
    assert is_symmetric_iterative(root) is True

def test_is_symmetric_single_node():
    """Test a tree with only a root node is symmetric."""
    root = TreeNode(1)
    assert is_symmetric(root) is True
    assert is_symmetric_iterative(root) is True

def test_is_symmetric_simple_symmetric_tree():
    """Test a simple symmetric tree [1, 2, 2]"""
    #    1
    #  / \
    # 2   2
    root = TreeNode(1, TreeNode(2), TreeNode(2))
    assert is_symmetric(root) is True
    assert is_symmetric_iterative(root) is True

def test_is_symmetric_complex_symmetric_tree():
    """Test a more complex symmetric tree structure."""
    # Example from docstring: [1,2,2,3,4,4,3]
    #     1
    #   /   \
    #  2     2
    # / \   / \
    #3   4 4   3
    root = TreeNode(1,
        TreeNode(2, TreeNode(3), TreeNode(4)),
        TreeNode(2, TreeNode(4), TreeNode(3))
    )
    assert is_symmetric(root) is True
    assert is_symmetric_iterative(root) is True

def test_is_symmetric_simple_asymmetric_tree():
    """Test a tree that is clearly not symmetric."""
    #    1
    #   / \
    #  2   3
    root = TreeNode(1, TreeNode(2), TreeNode(3))
    assert is_symmetric(root) is False
    assert is_symmetric_iterative(root) is False

def test_is_symmetric_asymmetric_tree_unequal_values():
    """Test a tree where values mismatch."""
    #    1
    #   / \
    #  2   3
    # / \
    #4   3
    root = TreeNode(1,
        TreeNode(2, TreeNode(4), TreeNode(3)),
        TreeNode(3)
    )
    assert is_symmetric(root) is False
    assert is_symmetric_iterative(root) is False

def test_helper_symmetric_simple_tree():
    """Test the helper function on a simple symmetric tree."""
    #    1
    #  / \
    # 2   2
    root = TreeNode(1, TreeNode(2), TreeNode(2))
    # helper(left=2, right=2) should return True
    assert helper(root.left, root.right) is True

def test_helper_asymmetric_tree():
    """Test the helper function on an asymmetric tree."""
    #    1
    #  / \
    # 2   3
    root = TreeNode(1, TreeNode(2), TreeNode(3))
    # helper(left=2, right=3) should return False
    assert helper(root.left, root.right) is False

def test_helper_complex_symmetric_tree():
    """Test the helper function on the complex symmetric tree."""
    # Example from docstring: [1,2,2,3,4,4,3]
    #     1
    #   /   \
    #  2     2
    # / \   / \
    #3   4 4   3
    root = TreeNode(1,
        TreeNode(2, TreeNode(3), TreeNode(4)),
        TreeNode(2, TreeNode(4), TreeNode(3))
    )
    # helper(left=2, right=2) should be True
    assert helper(root.left, root.right) is True

def test_is_symmetric_iterative_simple_symmetric_tree():
    """Test the iterative function on a simple symmetric tree."""
    #    1
    #  / \
    # 2

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import is_symmetric, helper, is_symmetric_iterative

# Helper function to build a tree structure for testing
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def build_tree(nodes):
    """Utility to build a tree from a list representation (level order style for simplicity)"""
    if not nodes:
        return None
    
    root = TreeNode(nodes[0])
    queue = [root]
    i = 1
    while queue and i < len(nodes):
        node = queue.pop(0)
        
        # Left child
        if i < len(nodes) and nodes[i] is not None:
            node.left = TreeNode(nodes[i])
            queue.append(node.left)
        i += 1
        
        # Right child
        if i < len(nodes) and nodes[i] is not None:
            node.right = TreeNode(TreeNode(nodes[i])) # Simplified structure for testing
            queue.append(node.right)
        i += 1
        
    # A more robust way for testing specific structures is often better, 
    # but we'll rely on explicit construction for clarity based on the problem description.
    # For the examples given, we will construct them explicitly.
    return root

# --- Test Cases based on provided examples and required coverage ---

def test_is_symmetric_empty_tree():
    """Test case for an empty tree (root is None). Should return True."""
    root = None
    assert is_symmetric(root) is True

def test_is_symmetric_single_node():
    """Test case for a single node tree. Should return True."""
    root = TreeNode(1)
    assert is_symmetric(root) is True

def test_is_symmetric_simple_symmetric_tree():
    """Test case for a simple symmetric tree (e.g., [1, 2, 2, 3, 4, 4, 3])."""
    # Structure:
    #     1
    #   2   2
    # 3    4 4  3
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(2)
    root.left.left = TreeNode(3)
    root.left.right = TreeNode(4)
    root.right.left = TreeNode(4)
    root.right.right = TreeNode(3)
    
    assert is_symmetric(root) is True

def test_is_symmetric_complex_symmetric_tree():
    """Test case for a more complex symmetric tree."""
    # Structure:
    #     1
    #   2   2
    #  3   4 4
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(2)
    root.left.left = TreeNode(3)
    root.right.left = TreeNode(4)
    root.right.right = TreeNode(4)
    
    assert is_symmetric(root) is True

def test_is_symmetric_simple_asymmetric_tree():
    """Test case for a simple asymmetric tree."""
    # Structure:
    #     1
    #   2
    #    3
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.left.left = TreeNode(3)
    
    assert is_symmetric(root) is False

def test_is_symmetric_asymmetric_tree_unequal_values():
    """Test case where values mismatch immediately."""
    # Structure:
    #     1
    #   2
    #    3
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.left.left = TreeNode(3)
    
    # Modify to ensure mismatch in helper logic path
    root.left.left.val = 5 
    
    assert is_symmetric(root) is False

def test_helper_symmetric_simple_tree():
    """Test helper function with a simple symmetric tree to cover helper logic."""
    # Structure:
    #     1
    #   2   2
    # 3    4 4
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right