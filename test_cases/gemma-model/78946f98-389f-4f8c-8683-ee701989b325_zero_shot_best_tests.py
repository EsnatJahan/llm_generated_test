import pytest
from source_module import is_symmetric, helper, is_symmetric_iterative

# Helper function to build a tree structure for testing
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def build_tree_1():
    """Builds the symmetric tree: [1,2,2,3,4,4,3]"""
    #       1
    #     /   \
    #    2     2
    #   / \   / \
    #  3   4 4   3
    n3 = TreeNode(3)
    n4_L = TreeNode(4)
    n4_R = TreeNode(4)
    n3_R = TreeNode(3)

    n2_L = TreeNode(n3)
    n2_R = TreeNode(n4_L)
    n2_R.right = n4_R
    n2.left = n2_L

    n1 = TreeNode(1)
    n1.left = n2
    n1.right = n2_R

    return n1

def build_tree_2():
    """Builds a non-symmetric tree: [1,2,2,null,3,null,3]"""
    #       1
    #     /   \
    #    2     2
    #   /     / \
    #  3     null 3
    n3_L = TreeNode(3)
    n3_R = TreeNode(3)

    n2_L = TreeNode(n3_L)
    n2_R = n3_R
    n2.left = n2_L
    n2.right = n2_R

    n1 = TreeNode(1)
    n1.left = n2
    n1.right = n2

    return n1

def build_tree_3_single_node():
    """Builds a single node tree."""
    return TreeNode(5)

def build_tree_4_empty():
    """Builds an empty tree (None root)."""
    return None

def build_tree_5_simple_symmetric():
    """Builds a simple symmetric tree: [1,2,1]"""
    #     1
    #    / \
    #   2   2
    return TreeNode(1, TreeNode(2), TreeNode(2))

def build_tree_6_simple_asymmetric():
    """Builds a simple asymmetric tree: [1,2,3]"""
    #     1
    #    / \
    #   2   3
    return TreeNode(1, TreeNode(2), TreeNode(3))


def test_is_symmetric_empty_tree():
    """Test is_symmetric with an empty tree (root is None)."""
    root = build_tree_4_empty()
    assert is_symmetric(root) is True

def test_helper_empty_pair():
    """Test helper when both pointers are None (base case for symmetry)."""
    assert helper(None, None) is True

def test_helper_symmetric_pair():
    """Test helper for a perfectly symmetric pair of subtrees."""
    # Tree: [1,2,1]
    root = build_tree_5_simple_symmetric()
    # helper(root.left, root.right) -> helper(2, 2)
    # helper(2, 2) -> helper(None, None) AND helper(None, None) -> True
    assert helper(root.left, root.right) is True

def test_helper_asymmetric_value():
    """Test helper when node values are different."""
    # Tree: [1,2,3]
    root = build_tree_6_simple_asymmetric()
    # helper(2, 3) -> 2.val != 3.val -> False
    assert helper(root.left, root.right) is False

def test_helper_complex_symmetric():
    """Test helper on the complex symmetric tree [1,2,2,3,4,4,3]."""
    root = build_tree_1()
    # Expected: helper(n2.left, n2.right) -> helper(n2_L, n2_R)
    # n2_L is [3, 4], n2_R is [4, 3]
    #

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import is_symmetric, helper, is_symmetric_iterative

# Helper function to build a simple tree structure for testing
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def build_tree(nodes):
    """Helper to build a tree from a list representation (level order style for simplicity)"""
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
    # but we'll stick to simple construction based on the problem context.
    # For the provided examples, we will construct them explicitly.
    return root

# --- Tests for is_symmetric (Recursive) ---

def test_is_symmetric_empty_tree():
    """Test case for an empty tree (root is None). Should return True."""
    root = None
    assert is_symmetric(root) is True

def test_is_symmetric_single_node():
    """Test case for a single node tree. Should return True."""
    root = TreeNode(1)
    assert is_symmetric(root) is True

def test_is_symmetric_simple_symmetric():
    """Test case for a simple symmetric tree [1, 2, 2, 3, 4, 4, 3]. Should return True."""
    # Structure:
    #     1
    #   2   2
    # 3   4 4  3
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(2)
    root.left.left = TreeNode(3)
    root.left.right = TreeNode(4)
    root.right.left = TreeNode(4)
    root.right.right = TreeNode(3)
    
    assert is_symmetric(root) is True

def test_is_symmetric_simple_asymmetric_value():
    """Test case for a tree where values mismatch. Should return False."""
    # Structure:
    #     1
    #   2
    #    3
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.left.left = TreeNode(3)
    
    assert is_symmetric(root) is False

def test_is_symmetric_complex_asymmetric():
    """Test case for a complex tree that is clearly asymmetric. Should return False."""
    # Structure:
    #     1
    #   2
    #  / \
    # 3   4
    #    / \
    #   5   6
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.left.left = TreeNode(3)
    root.left.right = TreeNode(4)
    root.left.right.left = TreeNode(5)
    root.left.right.right = TreeNode(6)
    
    assert is_symmetric(root) is False

def test_is_symmetric_edge_case_uneven_levels():
    """Test case for a tree that is structurally uneven but might pass if values match."""
    # Structure:
    #     1
    #   2
    #  /
    # 3
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.left.left = TreeNode(3)
    
    assert is_symmetric(root) is False

# --- Tests for helper (Recursive helper) ---

def test_helper_empty_pair():
    """Test helper when both pointers are None (Base case 1). Should return True."""
    assert helper(None, None) is True