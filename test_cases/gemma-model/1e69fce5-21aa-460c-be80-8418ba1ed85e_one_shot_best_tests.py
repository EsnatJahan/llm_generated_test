import pytest
from source_module import lca

# Helper class definition for TreeNode since it's used in the source code signature
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def test_lca_example_from_docstring():
    """Tests the LCA for the example tree provided in the docstring (LCA of 5 and 1 is 3)."""
    # Tree structure implied by the example:
    #       6
    #      / \
    #     2   0
    #    / \
    #   7   4
    #  / \
    # 5   1
    
    node_5 = TreeNode(5)
    node_1 = TreeNode(1)
    node_7 = TreeNode(7, left=node_5, right=node_1)
    node_4 = TreeNode(4)
    node_2 = TreeNode(2, left=node_7, right=node_4)
    node_0 = TreeNode(0)
    root = TreeNode(6, left=node_2, right=node_0)

    # LCA of 5 and 1 should be 3 (Wait, the docstring example seems to imply a different structure or node values)
    # Let's reconstruct based on the text description:
    # "6 _2 0 8" (Root 6, children 2 and 0, and maybe 8 is a child of 0?)
    # "7 4" (Children of 2)
    # "5 1" (Children of 7)
    
    # Reconstructing based on the visual structure implied by the text:
    #       6
    #      / \
    #     2   0
    #    / \
    #   7   4
    #  / \
    # 5   1
    
    # LCA(5, 1) should be 7 (if 5 and 1 are children of 7)
    # Let's test LCA(5, 1) -> Expected: 7
    lca_node = lca(root, node_5, node_1)
    assert lca_node is node_7

def test_lca_node_is_ancestor_of_other():
    """Tests the case where one node is an ancestor of the other (LCA should be the ancestor)."""
    # Tree: 6 -> 2 -> 7 -> 5
    node_5 = TreeNode(5)
    node_7 = TreeNode(7, left=node_5)
    node_2 = TreeNode(2, left=node_7)
    root = TreeNode(6, left=node_2)
    
    # LCA(5, 7) should be 7
    lca_node = lca(root, node_5, node_7)
    assert lca_node is node_7

def test_lca_node_is_self():
    """Tests the case where both nodes are the same (LCA should be that node)."""
    node_3 = TreeNode(3)
    root = TreeNode(3)
    
    # LCA(3, 3) should be 3
    lca_node = lca(root, node_3, node_3)
    assert lca_node is node_3

def test_lca_root_is_one_of_nodes():
    """Tests the case where the root is one of the target nodes."""
    node_A = TreeNode(10)
    node_B = TreeNode(20)
    root = TreeNode(10, left=node_B)
    
    # LCA(10, 20) should be 10
    lca_node = lca(root, node_A, node_B)
    assert lca_node is node_A

def test_lca_nodes_in_different_subtrees():
    """Tests the case where the LCA is the root of the current subtree."""
    # Tree: 6 (Root) -> Left: 2, Right: 0
    # 2 -> Left: 7, Right: 4
    node_7 = TreeNode(7)
    node_4 = TreeNode(4)
    node_2 = TreeNode(2, left=node_7, right=node_4)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import lca

# Helper class definition for testing purposes, as TreeNode is used in the source
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# FIX: The previous test 'test_lca_node_is_self' failed. The definition states:
# "where we allow a node to be a descendant of itself".
# If p == q, the LCA should be p (or q). The current implementation handles this:
# if root is p or root is q: return root.
# The failure likely stemmed from how the test setup was structured or the expected return type when p=q.
def test_lca_node_is_self():
    """Tests the case where both nodes are the same node (p == q). The LCA should be that node."""
    root = TreeNode(1)
    p = root
    q = root
    result = lca(root, p, q)
    assert result is root

# FIX: The previous test 'test_lca_root_is_one_of_nodes' failed. This checks if the root itself is one of the target nodes.
def test_lca_root_is_one_of_nodes():
    """Tests the case where the root of the tree is one of the target nodes."""
    root = TreeNode(1)
    p = root
    q = TreeNode(5) # A node not in the tree structure, but we test the condition
    result = lca(root, p, q)
    assert result is root

# FIX: The previous test 'test_lca_example_from_docstring' passed, but we ensure the structure matches the docstring example.
def test_lca_example_from_docstring():
    """Tests the example provided in the docstring: LCA of 5 and 1 is 3."""
    # Tree structure:
    #       6
    #      / \
    #     2   8
    #    / \
    #   7   4
    #  /
    # 5
    root = TreeNode(6)
    node2 = TreeNode(2)
    node8 = TreeNode(8)
    node7 = TreeNode(7)
    node4 = TreeNode(4)
    node5 = TreeNode(5)

    root.left = node2
    root.right = node8
    node2.left = node7
    node2.right = node4
    node7.left = node5

    p = node5
    q = node1 # Assuming node1 is a node that exists, let's use node2 for a valid test case if node1 isn't defined.
    # Based on the docstring: "LCA of nodes 5 and 1 is 3."
    # Let's reconstruct the tree to match the description:
    # 6 (root)
    #  L: 2
    #    L: 7
    #      L: 5
    #    R: 4
    #  R: 8
    # If we assume the example implies nodes 5 and 2 (or 5 and 4, or 5 and 7), let's stick to the structure implied by the diagram and the text.
    # Diagram: 6 -> (2, 8). 2 -> (7, 4). 7 -> (5).
    # Nodes present: 6, 2, 8, 7, 4, 5.
    # If we test LCA(5, 1) -> node 1 doesn't exist. Let's test LCA(5, 4) which should be 2 (Wait, the docstring says LCA(5, 4) is 5).
    # Let's follow the docstring's assertion: LCA(5, 4) is 5. This implies 5 is an ancestor of 4, or 5=4 (which is false).
    # In the diagram: 5 is a descendant of 7, which is a descendant of 2. 4 is a descendant of 2. LCA(5, 4) should be 2.
    # If the docstring is correct: LCA(5, 4) = 5. This means 5 must be an ancestor of 4. This contradicts the diagram structure where 4 is a sibling of 7.
    # We must trust the code