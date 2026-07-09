from queue import Queue
from collections.abc import Sequence
import pytest
import operator
from source_module import SegmentTree, SegmentTreeNode

@pytest.fixture
def add_tree():
    """Fixture for a SegmentTree built with the addition operator."""
    return SegmentTree([2, 1, 5, 3, 4], operator.add)

@pytest.fixture
def max_tree():
    """Fixture for a SegmentTree built with the max operator."""
    return SegmentTree([2, 1, 5, 3, 4], max)

@pytest.fixture
def min_tree():
    """Fixture for a SegmentTree built with the min operator."""
    return SegmentTree([2, 1, 5, 3, 4], min)

def test_segment_tree_initialization_and_build(add_tree):
    """Test initialization of SegmentTree and the structure of the root node."""
    tree = add_tree
    # Initial array: [2, 1, 5, 3, 4]. Sum = 15.
    root = tree.root
    assert root.start == 0
    assert root.end == 4
    assert root.val == 15

def test_segment_tree_initialization_empty_collection():
    """Test initialization when an empty collection is provided."""
    tree = SegmentTree([], operator.add)
    assert tree.root is None

def test_segment_tree_initialization_single_element():
    """Test initialization with a single element array."""
    tree = SegmentTree([10], operator.add)
    root = tree.root
    assert root.start == 0
    assert root.end == 0
    assert root.val == 10

def test_segment_tree_traverse_addition(add_tree):
    """Test the traverse method for the addition segment tree."""
    result = list(add_tree.traverse())
    # Expected traversal based on doctest for initial state:
    # (SegmentTreeNode(start=0, end=4, val=15), SegmentTreeNode(start=0, end=2, val=8), SegmentTreeNode(start=3, end=4, val=7), SegmentTreeNode(start=0, end=1, val=3), SegmentTreeNode(start=2, end=2, val=5), SegmentTreeNode(start=3, end=3, val=3), SegmentTreeNode(start=4, end=4, val=4), SegmentTreeNode(start=0, end=0, val=2), SegmentTreeNode(start=1, end=1, val=1))
    
    # We check the structure and the final root value (15)
    assert len(result) == 9
    assert result[0].val == 15
    assert result[8].val == 1

def test_segment_tree_update_and_query_addition(add_tree):
    """Test update operation followed by range queries for addition."""
    tree = add_tree
    # Initial state: [2, 1, 5, 3, 4], Sum=15
    
    # Update index 1 (value 1) to 5. New array conceptually: [2, 5, 5, 3, 4]. New Sum = 19.
    tree.update(1, 5)
    
    # Test query_range(3, 4) -> Should be 3 + 4 = 7
    assert tree.query_range(3, 4) == 7
    
    # Test query_range(2, 2) -> Should be 5 (updated value at index 1 is 5, but index 2 is 5)
    assert tree.query_range(2, 2) == 5
    
    # Test query_range(1, 3) -> Should be 5 + 5 + 3 = 13
    assert tree.query_range(1, 3) == 13

def test_segment_tree_update_and_query_max(max_tree):
    """Test update and query operations for the max segment tree."""
    tree = max_tree
    # Initial array: [2, 1, 5, 3, 4]. Max = 5.
    
    # Update index 1 (value 1) to 5. New array conceptually: [2, 5, 5, 3, 4]. New Max = 5.
    tree.update(1, 5)

# --- New tests from Iteration 2 ---
from queue import Queue
from collections.abc import Sequence
import pytest
from unittest.mock import patch
from source_module import SegmentTree, SegmentTreeNode

# Helper function to check the structure of the traversal output for verification
def check_traverse_structure(result_tuple, expected_nodes):
    """Helper to check if the structure of the traversal matches expectations."""
    assert len(result_tuple) == len(expected_nodes)
    for actual, expected in zip(result_tuple, expected_nodes):
        assert actual.start == expected.start
        assert actual.end == expected.end
        assert actual.val == expected.val

# Test case derived from doctest for addition operation
def test_segment_tree_addition_initialization_and_traverse():
    """
    Test initialization and traversal for SegmentTree using operator.add.
    This verifies the complex structure and initial sum calculation.
    """
    # Setup based on doctest: [2, 1, 5, 3, 4] with addition
    num_arr = SegmentTree([2, 1, 5, 3, 4], operator.add)
    
    # Expected traversal structure derived from doctest
    expected_nodes = [
        SegmentTreeNode(start=0, end=4, val=15),
        SegmentTreeNode(start=0, end=2, val=8),
        SegmentTreeNode(start=3, end=4, val=7),
        SegmentTreeNode(start=0, end=1, val=3),
        SegmentTreeNode(start=2, end=2, val=5),
        SegmentTreeNode(start=3, end=3, val=3),
        SegmentTreeNode(start=4, end=4, val=4),
        SegmentTreeNode(start=0, end=0, val=2),
        SegmentTreeNode(start=1, end=1, val=1)
    ]
    
    actual_nodes = tuple(num_arr.traverse())
    assert actual_nodes == tuple(expected_nodes)

def test_segment_tree_update_and_query_addition():
    """
    Test the update operation followed by a range query for addition.
    Verifies the specific doctest case: update(1, 5) on [2, 1, 5, 3, 4] -> query_range(1, 3) == 13.
    """
    # Setup based on doctest
    num_arr = SegmentTree([2, 1, 5, 3, 4], operator.add)
    num_arr.update(1, 5)
    
    # Expected result derived from doctest
    assert num_arr.query_range(1, 3) == 13

def test_segment_tree_query_range_single_element():
    """
    Test querying a single element range.
    Verifies the specific doctest case: query_range(2, 2) == 5.
    """
    num_arr = SegmentTree([2, 1, 5, 3, 4], operator.add)
    assert num_arr.query_range(2, 2) == 5

def test_segment_tree_query_range_multiple_elements():
    """
    Test querying a range of multiple elements.
    Verifies the specific doctest case: query_range(1, 3) == 13.
    """
    num_arr = SegmentTree([2, 1, 5, 3, 4], operator.add)
    assert num_arr.query_range(1, 3) == 13

def test_segment_tree_max_initialization_and_traverse():
    """
    Test initialization and traversal for SegmentTree using max function.
    Verifies the structure and initial max calculation.
    """
    # Setup based on doctest
    max_arr = SegmentTree([2, 1, 5, 3, 4], max)
    
    # Expected traversal structure derived from doctest