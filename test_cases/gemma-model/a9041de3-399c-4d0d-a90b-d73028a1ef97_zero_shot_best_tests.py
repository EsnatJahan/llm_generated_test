import pytest
from source_module import closest_value

# Helper function to create a simple BST structure for testing
# Node structure: TreeNode(val, left, right)
# Example BST:
#      5
#     / \
#    3   7
#   / \ / \
#  2  4 6  8

@pytest.fixture
def simple_bst():
    """Provides a fixture for a simple Binary Search Tree."""
    #      5
    #     / \
    #    3   7
    #   / \ / \
    #  2  4 6  8
    root = TreeNode(5)
    root.left = TreeNode(3)
    root.right = TreeNode(7)
    root.left.left = TreeNode(2)
    root.left.right = TreeNode(4)
    root.right.left = TreeNode(6)
    root.right.right = TreeNode(8)
    return root

def test_closest_value_target_at_root_value(simple_bst):
    """Tests the case where the target is exactly the root's value."""
    root = simple_bst
    target = 5.0
    # Expected: 5 (since abs(5-5)=0, and it's guaranteed to be unique closest)
    assert closest_value(root, target) == 5

def test_closest_value_target_closer_to_left_subtree(simple_bst):
    """Tests a target value closer to the left subtree values (e.g., target 3.5)."""
    root = simple_bst
    target = 3.5
    # Distances: |3.5 - 5| = 1.5. |3.5 - 3| = 0.5. |3.5 - 2| = 1.5.
    # Closest is 3.
    assert closest_value(root, target) == 3

def test_closest_value_target_closer_to_right_subtree(simple_bst):
    """Tests a target value closer to the right subtree values (e.g., target 6.5)."""
    root = simple_bst
    target = 6.5
    # Distances: |6.5 - 5| = 1.5. |6.5 - 7| = 0.5. |6.5 - 6| = 0.5.
    # The problem guarantees only one unique value is closest.
    # If target=6.5, both 6 and 7 are distance 0.5. We must check the recursion path.
    # Path: 5 -> 7. Closest to 7 is 7 (dist 0).
    # If we trace:
    # closest_value(5, 6.5): a=5. target > 5, kid=7.
    #   closest_value(7, 6.5): a=7. target < 7, kid=6.
    #     closest_value(6, 6.5): a=6. target > 6, kid=8.
    #       closest_value(8, 6.5): a=8. target < 8, kid=None. Returns 8.
    #     b = 8. Returns min((7, 8), key=lambda x: abs(6.5-x)).
    #     abs(6.5-7) = 0.5. abs(6.5-8) = 1.5. Returns 7.
    #   b = 7. Returns min((5, 7), key=lambda x: abs(6.5-x)).
    #   abs(6.5-5) = 1.5. abs(6.5-7) = 0.5. Returns 7.
    assert closest_value(root, target) == 7

def test_closest_value_target_in_leaf_node(simple_bst):
    """Tests a target value that is exactly a leaf node value."""
    root = simple_bst
    target = 4.0
    # Expected: 4
    assert closest_value(root, target) == 4

def test_closest_value_target_between_two_nodes(simple_bst):
    """Tests a target value exactly between two nodes (e.g., target 4.5)."""
    root = simple_bst
    target = 4.5
    # Distances: |

# --- New tests from Iteration 2 ---
from unittest.mock import Mock
import pytest
from unittest.mock import MagicMock
from source_module import closest_value

# Mock TreeNode class structure for testing purposes, as it's not defined in the source module
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

def test_closest_value_target_is_root_value():
    """
    FIX: Test case where the target is exactly the root's value.
    This covers the initial assignment 'a = root.val' and subsequent logic.
    """
    # Setup: Root value is 5. Target is 5.0
    root = TreeNode(5)
    target = 5.0
    # Expected: Since target == a, kid becomes root.right.
    # closest_value(root.right, 5.0) will be called.
    # If root.right is None, it should return 5.
    root.right = None
    
    # Tracing: a=5. target=5.0. target < a (5.0 < 5) is False. kid = root.right (None).
    # if not kid: return a (returns 5).
    assert closest_value(root, target) == 5

def test_closest_value_target_less_than_root():
    """
    FIX: Test case where the target is less than the root's value, forcing traversal left.
    This tests the 'target < a' branch.
    """
    # Setup: Root value is 10. Target is 3.0
    root = TreeNode(10)
    root.left = TreeNode(5)
    root.right = TreeNode(15)
    target = 3.0
    
    # Tracing: a=10. target=3.0. target < a (3.0 < 10) is True. kid = root.left (Node 5).
    # Recurse: closest_value(Node 5, 3.0)
    #   Node 5: a=5. target=3.0. target < a (3.0 < 5) is True. kid = Node 5.left (None).
    #   if not kid: return a (returns 5).
    # Back to root: b=5.
    # return min((10, 5), key=lambda x: abs(3.0-x))
    # abs(3.0 - 10) = 7.0
    # abs(3.0 - 5) = 2.0
    # Minimum is 5.
    assert closest_value(root, target) == 5

def test_closest_value_target_greater_than_root():
    """
    FIX: Test case where the target is greater than the root's value, forcing traversal right.
    This tests the 'else' branch for determining 'kid'.
    """
    # Setup: Root value is 10. Target is 18.0
    root = TreeNode(10)
    root.left = TreeNode(5)
    root.right = TreeNode(15)
    target = 18.0
    
    # Tracing: a=10. target=18.0. target < a (18.0 < 10) is False. kid = root.right (Node 15).
    # Recurse: closest_value(Node 15, 18.0)
    #   Node 15: a=15. target=18.0. target < a (18.0 < 15) is False. kid = Node 15.right (None).
    #   if not kid: return a (returns 15).
    # Back to root: b=15.
    # return min((10, 15), key=lambda x: abs(18.0-x))
    # abs(18.0 - 10) = 8.0
    # abs(18.0 - 15) = 3.0
    # Minimum is 15.
    assert closest_value(root, target) == 15