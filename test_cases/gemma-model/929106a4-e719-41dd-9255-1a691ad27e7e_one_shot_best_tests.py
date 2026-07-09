from queue import Queue
from __future__ import annotations
import pytest
from source_module import swap, create_sparse, lowest_common_ancestor, breadth_first_search

def test_swap_basic_positive_integers():
    """Test swap function with two positive integers."""
    assert swap(2, 3) == (3, 2)

def test_swap_positive_integers_different():
    """Test swap function with two different positive integers."""
    assert swap(67, 12) == (12, 67)

def test_swap_positive_and_negative_integer():
    """Test swap function with a positive and a negative integer."""
    assert swap(3, -4) == (-4, 3)

def test_swap_negative_integers():
    """Test swap function with two negative integers."""
    # Test case: a=-5, b=-10
    # a^b = -5 ^ -10 = 15 (in 2's complement, depends on bit width, but Python handles it)
    # Let's rely on the XOR property: a^b^a = b.
    a, b = -5, -10
    result_a, result_b = swap(a, b)
    assert (result_a, result_b) == (-10, -5)

def test_swap_same_integers():
    """Test swap function when both integers are the same."""
    assert swap(5, 5) == (5, 5)

def test_create_sparse_max_node_6():
    """Test create_sparse with max_node = 6 based on documentation."""
    max_node = 6
    # Initialize parent structure as described in doctest setup
    parent = [[0, 0, 1, 1, 2, 2, 3]] + [[0] * 7 for _ in range(19)]
    result = create_sparse(max_node=max_node, parent=parent)
    
    # Check parent[0]
    assert result[0] == [0, 0, 1, 1, 2, 2, 3]
    # Check parent[1]
    assert result[1] == [0, 0, 0, 0, 1, 1, 1]
    # Check parent[2]
    assert result[2] == [0, 0, 0, 0, 0, 0, 0]

def test_create_sparse_max_node_1():
    """Test create_sparse with max_node = 1 based on documentation."""
    max_node = 1
    # Initialize parent structure as described in doctest setup
    parent = [[0, 0]] + [[0] * 2 for _ in range(19)]
    result = create_sparse(max_node=max_node, parent=parent)
    
    # Check parent[0]
    assert result[0] == [0, 0]
    # Check parent[1]
    assert result[1] == [0, 0]

def test_lowest_common_ancestor_example_1():
    """Test lowest_common_ancestor case matching documentation example (u=4, v=5)."""
    level = [-1, 0, 1, 1, 2, 2, 2]
    # parent structure derived from documentation for this test case
    parent = [[0, 0, 1, 1, 2, 2, 3],[0, 0, 0, 0, 1, 1, 1]] + [[0] * 17 for _ in range(17)]
    
    # Expected result from documentation: 2
    result = lowest_common_ancestor(u=4, v=5, level=level, parent=parent)
    assert result == 2

def test_lowest_common_ancestor_example_2():
    """Test lowest_common_ancestor case matching documentation example (u=4, v=6)."""
    level = [-1, 0, 1, 1, 2, 2, 2]
    parent = [[0, 0, 1, 1, 2, 2, 3],[0, 0, 0, 0, 1, 1, 1]] + [[0] * 17 for _ in range(17)]
    
    # Expected result

# --- New tests from Iteration 2 ---
from unittest.mock import call
from queue import Queue
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import swap, create_sparse, lowest_common_ancestor, breadth_first_search

def test_swap_basic_positive_integers():
    """Test swap function with two positive integers."""
    assert swap(2, 3) == (3, 2)

def test_swap_positive_and_negative_integer():
    """Test swap function with a positive and a negative integer."""
    assert swap(3, -4) == (-4, 3)

def test_swap_same_integers():
    """Test swap function when given the same integer twice."""
    assert swap(5, 5) == (5, 5)

def test_create_sparse_max_node_6():
    """Test create_sparse with max_node = 6 based on doctest."""
    # Setup based on doctest structure
    max_node = 6
    parent = [[0, 0, 1, 1, 2, 2, 3]] + [[0] * 7 for _ in range(19)]
    result = create_sparse(max_node=max_node, parent=parent)
    
    # Check parent[0]
    assert result[0] == [0, 0, 1, 1, 2, 2, 3]
    # Check parent[1]
    assert result[1] == [0, 0, 0, 0, 1, 1, 1]
    # Check parent[2]
    assert result[2] == [0, 0, 0, 0, 0, 0, 0]

def test_create_sparse_max_node_1():
    """Test create_sparse with max_node = 1 based on doctest."""
    # Setup based on doctest structure
    max_node = 1
    parent = [[0, 0]] + [[0] * 2 for _ in range(19)]
    result = create_sparse(max_node=max_node, parent=parent)
    
    # Check parent[0]
    assert result[0] == [0, 0]
    # Check parent[1]
    assert result[1] == [0, 0]

def test_lowest_common_ancestor_standard_case():
    """Test LCA calculation based on provided doctest values."""
    # Setup based on doctest structure
    level = [-1, 0, 1, 1, 2, 2, 2]
    # The parent structure provided in the doctest is complex, we must reconstruct it carefully.
    # The doctest uses parent structure up to index 16 for the initial call.
    parent_initial = [[0, 0, 1, 1, 2, 2, 3], [0, 0, 0, 0, 1, 1, 1]] + [[0] * 7 for _ in range(17)]
    
    # Test case 1: LCA(4, 5) -> 2
    result1 = lowest_common_ancestor(u=4, v=5, level=level, parent=parent_initial)
    assert result1 == 2

    # Test case 2: LCA(4, 6) -> 1
    result2 = lowest_common_ancestor(u=4, v=6, level=level, parent=parent_initial)
    assert result2 == 1

    # Test case 3: LCA(2, 3) -> 1
    result3 = lowest_common_ancestor(u=2, v=3, level=level, parent=parent_initial)
    assert result3 == 1

    # Test case 4: LCA(6, 6) -> 6
    result4 = lowest_common_ancestor(u=6, v=6, level=level, parent=parent_initial)
    assert result4 == 6

def test_breadth_first_search_complex_graph():
    """Test BFS on a complex graph structure matching the doctest."""
    # Setup based on doctest structure
    level = [-1] * 7
    parent = [[0] * 7 for _ in range(20)]