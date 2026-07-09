import pytest
from source_module import closest_value

# Definition for a binary tree node used for testing
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

def test_closest_value_target_is_root_value():
    """Test case where the target is exactly the root value."""
    root = TreeNode(10)
    # Since the logic compares abs(target - x), if target=10, it should return 10.
    assert closest_value(root, 10.0) == 10

def test_closest_value_target_closer_to_left():
    """Test case where the target is closer to the left subtree's root."""
    # Tree structure: 10 (root) -> left: 5
    root = TreeNode(10)
    root.left = TreeNode(5)
    
    # Target 6.0. |6-10|=4, |6-5|=1. Should return 5.
    assert closest_value(root, 6.0) == 5

def test_closest_value_target_closer_to_right():
    """Test case where the target is closer to the right subtree's root."""
    # Tree structure: 10 (root) -> right: 15
    root = TreeNode(10)
    root.right = TreeNode(15)
    
    # Target 14.0. |14-10|=4, |14-15|=1. Should return 15.
    assert closest_value(root, 14.0) == 15

def test_closest_value_target_in_left_subtree():
    """Test case where the target is deep within the left subtree."""
    # Tree structure: 10 -> left: 5 -> left: 2
    root = TreeNode(10)
    root.left = TreeNode(5)
    root.left.left = TreeNode(2)
    
    # Target 3.0.
    # Candidates: 10, 5, 2.
    # |3-10|=7, |3-5|=2, |3-2|=1. Should return 2.
    assert closest_value(root, 3.0) == 2

def test_closest_value_target_in_right_subtree():
    """Test case where the target is deep within the right subtree."""
    # Tree structure: 10 -> right: 15 -> right: 20
    root = TreeNode(10)
    root.right = TreeNode(15)
    root.right.right = TreeNode(20)
    
    # Target 18.0.
    # Candidates: 10, 15, 20.
    # |18-10|=8, |18-15|=3, |18-20|=2. Should return 20.
    assert closest_value(root, 18.0) == 20

def test_closest_value_boundary_case_between_two_nodes():
    """Test case where the target is exactly halfway between two nodes."""
    # Tree structure: 10 (root) -> left: 5
    root = TreeNode(10)
    root.left = TreeNode(5)
    
    # Target 7.5. |7.5-10|=2.5, |7.5-5|=2.5.
    # The problem statement guarantees "only one unique value in the BST that is closest".
    # The implementation uses min(..., key=lambda x: abs(target-x)). 
    # If abs values are equal, the one encountered first by min() is chosen.
    # In the recursive step: return min((a,b), key=lambda x: abs(target-x))
    # If a=10, b=5, abs(7.5-10)=2.5, abs(7.5-5)=2.5. min() will return 10 (the first element in the tuple if keys are equal).
    assert closest_value(root, 7.5) == 10

def test_closest_value_single_node_tree():
    """Test case for a tree consisting only of the root node."""
    root = TreeNode(42)
    # Target 100.0.