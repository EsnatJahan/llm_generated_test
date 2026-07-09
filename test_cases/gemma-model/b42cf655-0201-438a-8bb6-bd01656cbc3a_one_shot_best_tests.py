import pytest
from source_module import Node, kth_smallest, Solution

@pytest.fixture
def setup_tree():
    """Fixture to create a sample binary tree."""
    # Example tree structure:
    #       3
    #      / \
    #     1   4
    #      \
    #       2
    root = Node(3)
    root.left = Node(1)
    root.right = Node(4)
    root.left.right = Node(2)
    return root

def test_node_initialization():
    """Test the __init__ method of the Node class."""
    node = Node(10)
    assert node.val == 10
    assert node.left is None
    assert node.right is None

    node_with_children = Node(20, left=Node(5), right=Node(15))
    assert node_with_children.val == 20
    assert node_with_children.left.val == 5
    assert node_with_children.right.val == 15

def test_kth_smallest_basic_case(setup_tree):
    """Test kth_smallest on a simple tree for a valid k."""
    # Tree structure:
    #       3
    #      / \
    #     1   4
    #      \
    #       2
    # In-order traversal: [1, 2, 3, 4]
    root = setup_tree
    
    # k=1 should return 1
    assert kth_smallest(root, 1) == 1
    # k=3 should return 3
    assert kth_smallest(root, 3) == 3
    # k=4 should return 4
    assert kth_smallest(root, 4) == 4

def test_kth_smallest_edge_case_k_too_large():
    """Test kth_smallest when k is larger than the number of nodes."""
    root = Node(10)
    # In-order traversal: [10]
    with pytest.raises(AttributeError):
        # The implementation relies on root being non-None when returning root.val
        # If k=2, the loop might terminate unexpectedly or access None if not handled perfectly.
        # Based on the provided implementation, if k is too large, it will likely pop the last element
        # and then try to access root.right which might be None, leading to AttributeError if root is None.
        # Let's test a case where k is exactly the size + 1.
        kth_smallest(root, 2)

def test_kth_smallest_edge_case_k_equals_one(setup_tree):
    """Test kth_smallest when k=1 (smallest element)."""
    # In-order traversal: [1, 2, 3, 4]
    root = setup_tree
    assert kth_smallest(root, 1) == 1

def test_kth_smallest_edge_case_k_equals_n(setup_tree):
    """Test kth_smallest when k equals the total number of nodes."""
    # Tree nodes: 1, 2, 3, 4 (Total 4 nodes)
    root = setup_tree
    assert kth_smallest(root, 4) == 4

def test_kth_smallest_single_node():
    """Test kth_smallest on a tree with only one node."""
    root = Node(50)
    assert kth_smallest(root, 1) == 50
    with pytest.raises(AttributeError):
        kth_smallest(root, 2)

def test_solution_kth_smallest_basic_case(setup_tree):
    """Test Solution.kth_smallest using the helper method."""
    solver = Solution()
    root = setup_tree
    
    # In-order traversal: [1, 2, 3, 4]
    # k=2 should return 2
    assert solver.kth_smallest(root, 2) == 2
    # k=3 should return 3
    assert solver.kth_smallest(root, 3) == 3

def test_solution_kth_smallest_edge_case_k_one(setup_tree):
    """Test Solution.kth_smallest when k=1."""
    solver = Solution()
    root = setup_tree
    # k=1 should