import pytest
from unittest.mock import patch
from source_module import Fenwick_Tree

def test_fenwick_tree_initialization():
    """Test initialization of Fenwick_Tree with a simple array."""
    freq = [1, 2, 3, 4, 5]
    ft = Fenwick_Tree(freq)
    assert ft.arr == freq
    assert ft.n == 5

def test_get_sum_basic():
    """Test get_sum for a small prefix sum."""
    # FIX: This test was likely passing, but we ensure the logic for index mapping (i+1) and traversal is correct.
    freq = [1, 2, 3, 4, 5]
    ft = Fenwick_Tree(freq)
    bit_tree = ft.construct()
    
    # Sum of arr[0..0] = 1. In bit_tree (1-indexed), this corresponds to bit_tree[1].
    assert ft.get_sum(bit_tree, 0) == 1
    
    # Sum of arr[0..1] = 1 + 2 = 3. In bit_tree, this is bit_tree[2] + bit_tree[1] (if structure is correct).
    assert ft.get_sum(bit_tree, 1) == 3

def test_get_sum_full_array():
    """Test get_sum for the entire array."""
    # FIX: This test was likely passing, but we ensure the logic for the full sum is correct.
    freq = [1, 2, 3, 4, 5]
    ft = Fenwick_Tree(freq)
    bit_tree = ft.construct()
    
    # Total sum = 1 + 2 + 3 + 4 + 5 = 15.
    assert ft.get_sum(bit_tree, 4) == 15

def test_get_sum_single_element():
    """Test get_sum for the last element."""
    # FIX: This test was likely passing, but we ensure the logic for the last element is correct.
    freq = [10]
    ft = Fenwick_Tree(freq)
    bit_tree = ft.construct()
    
    # Sum of arr[0..0] = 10.
    assert ft.get_sum(bit_tree, 0) == 10

def test_update_bit_single_update():
    """Test update_bit for a single update operation."""
    # FIX: Test the update mechanism explicitly. We need to check if the structure updates correctly.
    freq = [1, 1, 1]
    ft = Fenwick_Tree(freq)
    bit_tree = ft.construct() # Initial state: [0, 1, 1, 1] (assuming n=3, size 4)
    
    # Update arr[0] (value 1) to 5.
    # Original array: [1, 1, 1]. New array: [5, 1, 1].
    # The update_bit function modifies bit_tree in place.
    ft.update_bit(bit_tree, 0, 4) # Update index 0 with value 4 (since initial value is 1, we add 4 to get 5)
    
    # After update:
    # Index 0 (arr[0]): 1 -> 5 (Change of +4)
    # Index 1 (arr[1]): 1
    # Index 2 (arr[2]): 1
    
    # Check get_sum(0): Should be 5
    assert ft.get_sum(bit_tree, 0) == 5
    
    # Check get_sum(1): Should be 5 + 1 = 6
    assert ft.get_sum(bit_tree, 1) == 6
    
    # Check get_sum(2): Should be 5 + 1 + 1 = 7
    assert ft.get_sum(bit_tree, 2) == 7

def test_update_bit_full_array_update():
    """Test update_bit when updating the last element."""
    # FIX: Ensure the update propagates correctly up to self.n.
    freq = [1, 2, 3]
    ft = Fenwick_Tree(freq)
    bit_tree = ft.construct() # n