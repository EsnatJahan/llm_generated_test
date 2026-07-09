import pytest
from source_module import TreeNode, validate_bst

def test_validate_bst_empty_tree():
    """Test case for an empty tree (None node). Should return (True, None, None)."""
    result = validate_bst(None)
    assert result == (True, None, None)

def test_validate_bst_single_node_tree_valid():
    """Test case for a single node tree, which is a valid BST."""
    root = TreeNode(10)
    result = validate_bst(root)
    # Expected: (True, root.val, root.val)
    assert result == (True, 10, 10)

def test_validate_bst_single_node_tree_invalid_concept():
    """
    Test case for a single node tree. The logic should still pass, 
    returning (True, val, val).
    """
    root = TreeNode(5)
    result = validate_bst(root)
    assert result == (True, 5, 5)

def test_validate_bst_valid_simple_tree():
    """Test case for a simple, valid BST."""
    #      10
    #     /  \
    #    5    15
    root = TreeNode(10)
    root.left = TreeNode(5)
    root.right = TreeNode(15)
    
    result = validate_bst(root)
    # Expected: (True, min_value=5, max_value=15)
    assert result == (True, 5, 15)

def test_validate_bst_valid_complex_tree():
    """Test case for a more complex, valid BST."""
    #       20
    #      /  \
    #     10   30
    #    / \   / \
    #   5  15 25  35
    root = TreeNode(20)
    root.left = TreeNode(10)
    root.right = TreeNode(30)
    root.left.left = TreeNode(5)
    root.left.right = TreeNode(15)
    root.right.left = TreeNode(25)
    root.right.right = TreeNode(35)
    
    result = validate_bst(root)
    # Expected: (True, min_value=5, max_value=35)
    assert result == (True, 5, 35)

def test_validate_bst_invalid_left_subtree():
    """Test case where the left subtree violates the BST property (left child > root)."""
    #      10
    #     / \
    #    15  5  <-- Invalid: 15 > 10
    root = TreeNode(10)
    root.left = TreeNode(15)
    root.left.left = TreeNode(5)
    
    result = validate_bst(root)
    # Expected: (False, min_value=10, max_value=10) (minn_left is None, so node.val=10 is used)
    assert result[0] is False
    assert result[1] == 10
    assert result[2] == 10

def test_validate_bst_invalid_right_subtree():
    """Test case where the right subtree violates the BST property (right child < root)."""
    #      10
    #     / \
    #    5   8  <-- Invalid: 8 < 10 (Wait, this is valid. Let's make it invalid)
    #      10
    #     / \
    #    5   3  <-- Invalid: 3 < 10 (This is valid for the right side if 3 is the right child)
    # Let's test:
    #      10
    #     / \
    #    5   12
    #       /
    #      3  <-- Invalid: 3 < 10 (This is fine, 3 is in the left subtree of 12)
    # Let's test:
    #      10
    #     / \
    #    5   8
    #       /
    #      7  <-- Invalid: 7 is in the right subtree of 5, but 7 > 5. This is fine.
    # Let's test:
    #      10
    #     / \