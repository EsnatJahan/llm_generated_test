from queue import Queue
from __future__ import annotations
import pytest
from source_module import swap, create_sparse, lowest_common_ancestor, breadth_first_search

def test_swap_positive_integers():
    """Test swap function with two positive integers."""
    assert swap(2, 3) == (3, 2)
    assert swap(3, 4) == (4, 3)
    assert swap(67, 12) == (12, 67)

def test_swap_with_negative_integer():
    """Test swap function with a negative integer."""
    assert swap(3, -4) == (-4, 3)
    assert swap(-5, 10) == (10, -5)

def test_swap_with_zero():
    """Test swap function when one of the integers is zero."""
    assert swap(5, 0) == (0, 5)
    assert swap(0, -1) == (-1, 0)

def test_create_sparse_max_node_6():
    """Test create_sparse with max_node = 6 based on doctests."""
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
    """Test create_sparse with max_node = 1 based on doctests."""
    max_node = 1
    # Initialize parent structure as described in doctest setup
    parent = [[0, 0]] + [[0] * 2 for _ in range(19)]
    result = create_sparse(max_node=max_node, parent=parent)
    
    # Check parent[0]
    assert result[0] == [0, 0]
    # Check parent[1]
    assert result[1] == [0, 0]

def test_lowest_common_ancestor_example_1():
    """Test lowest_common_ancestor based on doctest example 1 (u=4, v=5)."""
    level = [-1, 0, 1, 1, 2, 2, 2]
    # parent structure derived from doctest setup
    parent = [[0, 0, 1, 1, 2, 2, 3], [0, 0, 0, 0, 1, 1, 1]] + [[0] * 7 for _ in range(17)]
    
    # Expected result from doctest: 2
    result = lowest_common_ancestor(u=4, v=5, level=level, parent=parent)
    assert result == 2

def test_lowest_common_ancestor_example_2():
    """Test lowest_common_ancestor based on doctest example 2 (u=4, v=6)."""
    level = [-1, 0, 1, 1, 2, 2, 2]
    parent = [[0, 0, 1, 1, 2, 2, 3], [0, 0, 0, 0, 1, 1, 1]] + [[0] * 7 for _ in range(17)]
    
    # Expected result from doctest: 1
    result = lowest_common_ancestor(u=4, v=6, level=level, parent=parent)
    assert result == 1

def test_lowest_common_ancestor_example_3():
    """Test lowest_common_ancestor based on doctest example 3 (u=2, v=3)."""
    level = [-1, 0, 1, 1, 2, 2, 2]