import pytest
from source_module import MaxFenwickTree

def test_max_fenwick_tree_initialization():
    """Test initialization of MaxFenwickTree sets up size and internal arrays correctly."""
    ft = MaxFenwickTree(5)
    assert ft.size == 5
    assert len(ft.arr) == 5
    assert len(ft.tree) == 5
    assert ft.arr == [0] * 5
    assert ft.tree == [0] * 5

def test_get_next_function():
    """Test the get_next static method for index calculation."""
    assert MaxFenwickTree.get_next(0) == 1
    assert MaxFenwickTree.get_next(1) == 3
    assert MaxFenwickTree.get_next(2) == 3
    assert MaxFenwickTree.get_next(3) == 7

def test_get_prev_function():
    """Test the get_prev static method for index calculation."""
    assert MaxFenwickTree.get_prev(0) == 0
    assert MaxFenwickTree.get_prev(1) == 0
    assert MaxFenwickTree.get_prev(2) == 1
    assert MaxFenwickTree.get_prev(3) == 2

def test_update_basic_operation():
    """Test a simple update operation and check internal state."""
    ft = MaxFenwickTree(5)
    ft.update(2, 20)
    # We cannot directly assert internal state (self.arr, self.tree) without breaking encapsulation,
    # but we can test query behavior which depends on update.
    # Based on documentation, update(4, 100) followed by query(0, 5) should yield 100 if no other updates occurred.
    ft.update(4, 100)
    assert ft.query(0, 5) == 100

def test_update_with_zero_value():
    """Test updating an index to 0."""
    ft = MaxFenwickTree(5)
    ft.update(4, 0)
    # After update(4, 0), the max in [0, 5) should be determined by previous non-zero values.
    # If only update(4, 0) happened, and initial state is 0, query(0, 5) should be 0.
    assert ft.query(0, 5) == 0

def test_update_with_overlapping_max():
    """Test update where the new value is smaller than the current max in the range."""
    ft = MaxFenwickTree(5)
    ft.update(4, 100)
    # Update index 2 with a smaller value
    ft.update(2, 20)
    # Querying [0, 5) should return max(100 at index 4, 20 at index 2) = 100
    assert ft.query(0, 5) == 100

def test_update_with_new_max():
    """Test update where the new value becomes the maximum in the range."""
    ft = MaxFenwickTree(5)
    ft.update(4, 0) # Initial state: all 0s
    ft.update(2, 20)
    # Update index 4 with a large value
    ft.update(4, 100)
    assert ft.query(0, 5) == 100

def test_query_from_documentation_example_1():
    """Test query based on the first documented example: ft = MaxFenwickTree(5), ft.query(0, 5) -> 0"""
    ft = MaxFenwickTree(5)
    # Initial state is all zeros
    assert ft.query(0, 5) == 0

def test_query_after_single_update_documentation_example_2():
    """Test query after update(4, 100) on size 5."""
    ft = MaxFenwickTree(5)
    ft.update(4, 100)
    # Expected: 100
    assert ft.query(0, 5) == 100