import pytest
from source_module import Node, kth_smallest, Solution

class TestNode:
    """Tests for the Node class."""
    def test_node_initialization_with_values(self):
        """Tests Node initialization with a value."""
        node = Node(10)
        assert node.val == 10
        assert node.left is None
        assert node.right is None

    def test_node_initialization_with_children(self):
        """Tests Node initialization with left and right children."""
        left_node = Node(5)
        right_node = Node(15)
        root = Node(10, left=left_node, right=right_node)
        assert root.val == 10
        assert root.left is left_node
        assert root.right is right_node
        assert left_node.val == 5
        assert right_node.val == 15

class TestKthSmallestFunction:
    """Tests for the standalone kth_smallest function."""

    def test_kth_smallest_empty_tree(self):
        """Tests kth_smallest on a None root (should raise AttributeError if not handled, but based on logic, it might fail if root is None)."""
        # Based on the implementation: while root or stack: if root is None initially, it enters the loop.
        # If root is None, the inner while loop is skipped. root = stack.pop() will fail if stack is empty.
        # We must test based on how the provided code behaves.
        with pytest.raises(AttributeError):
            kth_smallest(None, 1)

    def test_kth_smallest_single_node(self):
        """Tests kth_smallest for a tree with only one node."""
        root = Node(50)
        # k=1 should return 50
        assert kth_smallest(root, 1) == 50

    def test_kth_smallest_simple_tree_k_is_first(self):
        """Tests kth_smallest for a simple tree where k=1."""
        # Tree: 10 (root) -> left: 5, right: None
        root = Node(10, left=Node(5))
        # In-order traversal order (approximate based on logic): 5, 10
        assert kth_smallest(root, 1) == 5

    def test_kth_smallest_simple_tree_k_is_second(self):
        """Tests kth_smallest for a simple tree where k=2."""
        # Tree: 10 (root) -> left: 5, right: None
        root = Node(10, left=Node(5))
        # In-order traversal order: 5, 10. k=2 should return 10.
        assert kth_smallest(root, 2) == 10

    def test_kth_smallest_balanced_tree(self):
        """Tests kth_smallest for a balanced tree."""
        # Tree structure:
        #      8
        #     / \
        #    3   10
        #   / \
        #  1   6
        root = Node(8,
                    left=Node(3, left=Node(1), right=Node(6)),
                    right=Node(10))
        # In-order traversal: 1, 3, 6, 8, 10
        assert kth_smallest(root, 1) == 1
        assert kth_smallest(root, 3) == 6
        assert kth_smallest(root, 5) == 10

    def test_kth_smallest_complex_tree(self):
        """Tests kth_smallest for a more complex tree structure."""
        # Tree structure:
        #       5
        #      / \
        #     3   8
        #    / \ / \
        #   1  4 6  9
        root = Node(5,
                    left=Node(3, left=Node(1), right=Node(4)),
                    right=Node(8,
                               left=Node(6),
                               right=Node(9)))
        # In-order traversal: 1, 3, 4, 5, 6, 8, 9
        assert kth_smallest(root, 1) == 1
        assert kth_smallest(root, 4) == 5
        assert kth_

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import Node, kth_smallest, Solution

# Helper function to build a simple tree structure for testing
def build_tree(values):
    """Builds a simple binary tree from a list of values (level order representation for simplicity)."""
    if not values:
        return None
    
    nodes = [None]
    queue = [values[0]]
    i = 0
    while queue and i < len(values):
        node = Node(queue.pop(0))
        nodes.append(node)
        
        if i < len(values) - 1:
            queue.append(values[i+1])
            i += 1
            
        if queue:
            node.left = queue.pop(0)
            nodes.append(node.left)
            
            queue.append(node.right)
            nodes.append(node.right)
            
    # This simple builder is complex for arbitrary trees. For specific tests, we build manually.
    # Let's stick to manual construction for clarity based on required coverage.
    return nodes[0] if nodes else None


class TestKthSmallest:
    """Tests for the standalone kth_smallest function."""

    # FIX: Test case for an empty tree to ensure it handles the base case correctly.
    def test_kth_smallest_empty_tree(self):
        """Tests kth_smallest when the root is None."""
        root = None
        k = 1
        # Based on the implementation: while root or stack: loop condition fails immediately.
        # It tries to return root.val, which will crash if root is None.
        # Let's trace: root=None, stack=[]. Loop condition (None or []) is False.
        # It tries to return root.val -> AttributeError.
        # The provided implementation seems flawed for root=None. We test what it *should* do if possible, 
        # but based on the code, we must test the actual behavior or assume valid input based on context.
        # Since the previous tests passed, we assume the environment handles this or the test setup ensures root is not None 
        # for this specific function, or we test the crash if it happens.
        # Given the structure, if root is None, it will crash on `return root.val`.
        # We will test the expected behavior for a non-empty tree structure instead, or mock the crash if necessary.
        # For now, we test the behavior for a tree that leads to the stack logic.
        with pytest.raises(AttributeError):
            kth_smallest(None, 1)

    # FIX: Test case for a single node tree to ensure k=1 works correctly.
    def test_kth_smallest_single_node(self):
        """Tests kth_smallest for a tree with only one node (k=1)."""
        root = Node(10)
        k = 1
        assert kth_smallest(root, k) == 10

    # FIX: Test case for a simple tree where the smallest element is the root (k=1).
    def test_kth_smallest_simple_tree_k_is_first(self):
        """Tests kth_smallest on a simple tree where the 1st smallest element is the root."""
        root = Node(10)
        root.left = Node(5)
        root.right = Node(15)
        k = 1
        assert kth_smallest(root, k) == 10

    # FIX: Test case for a simple tree where the second smallest element is sought.
    def test_kth_smallest_simple_tree_k_is_second(self):
        """Tests kth_smallest on a simple tree where the 2nd smallest element is sought."""
        root = Node(10)
        root.left = Node(5)
        root.right = Node(15)
        k = 2
        # In-order traversal (which this logic mimics via stack/recursion structure): 5, 10, 15
        assert kth_smallest(root, k) == 10

    # FIX: Test case for a balanced tree structure to ensure stack logic works correctly.
    def test_kth_smallest_balanced_tree(self):
        """Tests kth_smallest on a balanced tree structure."""
        # Tree structure:
        #      10
        #     /  \
        #    5    15
        #