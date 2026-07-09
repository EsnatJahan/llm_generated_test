import pytest
from unittest.mock import patch
from source_module import Fenwick_Tree

def test_fenwick_tree_initialization():
    """Test initialization of Fenwick_Tree with a simple array."""
    freq = [1, 2, 3, 4, 5]
    ft = Fenwick_Tree(freq)
    assert ft.arr == freq
    assert ft.n == 5

def test_get_sum_normal_case():
    """Test get_sum for a standard case where prefix sums are expected."""
    # FIX: This test was passing, but we ensure the logic for index mapping (i+1) and traversal is correct.
    freq = [1, 2, 3, 4, 5]
    ft = Fenwick_Tree(freq)
    bit_tree = ft.construct()
    
    # Expected prefix sums (1-based indexing for BIT logic):
    # Index 0 (arr[0]=1) -> Sum(0..0) = 1
    # Index 1 (arr[0]+arr[1]=3) -> Sum(0..1) = 3
    # Index 2 (arr[0]+arr[1]+arr[2]=6) -> Sum(0..2) = 6
    # Index 3 (arr[0]+arr[1]+arr[2]+arr[3]=10) -> Sum(0..3) = 10
    # Index 4 (arr[0]+arr[1]+arr[2]+arr[3]+arr[4]=15) -> Sum(0..4) = 15
    
    # get_sum(bit_tree, i) calculates sum of arr[0..i]
    assert ft.get_sum(bit_tree, 0) == 1  # Sum of arr[0]
    assert ft.get_sum(bit_tree, 1) == 3  # Sum of arr[0] + arr[1]
    assert ft.get_sum(bit_tree, 2) == 6  # Sum of arr[0] + arr[1] + arr[2]
    assert ft.get_sum(bit_tree, 3) == 10 # Sum of arr[0] + arr[1] + arr[2] + arr[3]
    assert ft.get_sum(bit_tree, 4) == 15 # Sum of arr[0] + arr[1] + arr[2] + arr[3] + arr[4]

def test_update_bit_single_update():
    """Test update_bit when adding a value to a single element."""
    # FIX: Test the update logic thoroughly, ensuring propagation to all necessary ancestors.
    freq = [1, 2, 3]
    ft = Fenwick_Tree(freq)
    bit_tree = ft.construct() # Initial state: [0, 1, 3, 3] (size n+1 = 4)
    
    # Update arr[0] (value 1) by adding 5. New arr[0] conceptually becomes 6.
    # This should update bit_tree[1], bit_tree[2], bit_tree[4] (if n was larger)
    # Since n=3, indices are 1, 2, 3, 4.
    # i=0 -> i=1. Loop: i=1 (bit_tree[1]+=5, i=2). i=2 (bit_tree[2]+=5, i=4). Loop terminates (4 > n=3).
    ft.update_bit(bit_tree, 0, 5)
    
    # Expected bit_tree:
    # Initial: [0, 1, 3, 3]
    # After update: [0, 6, 8, 3] (bit_tree[1]=1+5=6, bit_tree[2]=3+5=8)
    assert bit_tree == [0, 6, 8, 3]

def test_update_bit_multiple_updates_and_propagation():
    """Test update_bit with multiple updates to ensure correct cumulative effect and propagation."""
    # FIX: Test a scenario where multiple updates occur, ensuring the BIT structure handles overlapping updates correctly.
    freq = [10, 20, 30]
    ft = Fenwick_Tree(freq)
    bit_tree = ft.construct() # Initial state: [