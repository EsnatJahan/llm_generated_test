import pytest
from source_module import TreeNode, validate_bst

def test_validate_bst_empty_tree():
    """Test validation for an empty tree (None node)."""
    is_bst, min_val, max_val = validate_bst(None)
    assert is_bst is True
    assert min_val is None
    assert max_val is None

def test_validate_bst_single_node():
    """Test validation for a tree with a single node."""
    root = TreeNode(10)
    is_bst, min_val, max_val = validate_bst(root)
    assert is_bst is True
    assert min_val == 10
    assert max_val == 10

def test_validate_bst_valid_simple_tree():
    """Test validation for a simple, valid BST."""
    #       20
    #      /  \
    #     10  30
    root = TreeNode(20)
    root.left = TreeNode(10)
    root.right = TreeNode(30)
    
    is_bst, min_val, max_val = validate_bst(root)
    assert is_bst is True
    assert min_val == 10
    assert max_val == 30

def test_validate_bst_valid_complex_tree():
    """Test validation for a more complex, valid BST."""
    #       50
    #      /  \
    #     30  70
    #    / \  / \
    #   20 40 60 80
    root = TreeNode(50)
    root.left = TreeNode(30)
    root.right = TreeNode(70)
    root.left.left = TreeNode(20)
    root.left.right = TreeNode(40)
    root.right.left = TreeNode(60)
    root.right.right = TreeNode(80)
    
    is_bst, min_val, max_val = validate_bst(root)
    assert is_bst is True
    assert min_val == 20
    assert max_val == 80

def test_validate_bst_invalid_left_subtree():
    """Test validation where the left subtree violates BST property (left child > root)."""
    #       20
    #      /  \
    #     30  10  <-- Invalid: 30 > 20
    root = TreeNode(20)
    root.left = TreeNode(30)
    root.right = TreeNode(10)
    
    is_bst, min_val, max_val = validate_bst(root)
    assert is_bst is False
    # When invalid, min_val should be the minimum encountered so far (10), max_val should be the max of the right subtree (10)
    # Tracing: validate_bst(30) returns (True, 30, 30). validate_bst(10) returns (True, 10, 10).
    # At node 20: maxx_left (30) > node.val (20) -> returns False.
    # It returns (False, minn_left if minn_left else node.val, maxx_right if maxx_right else node.val)
    # minn_left is 30. maxx_right is 10.
    assert min_val == 30
    assert max_val == 10

def test_validate_bst_invalid_right_subtree():
    """Test validation where the right subtree violates BST property (right child < root)."""
    #       20
    #      /  \
    #     10  15  <-- Invalid: 10 < 20 (Wait, this is valid if 10 is left child. Let's test right child violation)
    #       20
    #      /  \
    #     10  5  <-- Invalid: 5 < 20 (This is valid for right subtree if 5 is the right child of 20, but 5 < 20)
    # Let's construct a clear violation:
    #       20
    #      /  \
    #     10  5  <-- 5 is the right child, 5 < 20. This is fine.
    # Let's try:
    #