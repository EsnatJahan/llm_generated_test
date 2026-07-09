# no tests generated

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import comp_and_swap, bitonic_merge, bitonic_sort

def test_comp_and_swap_ascending_swap():
    """Test comp_and_swap when direction is 1 (ASCENDING) and array[index1] > array[index2]."""
    # FIX: Testing the first branch of the comparison logic for direction=1.
    arr = [12, 42, -21, 1]
    # Expected: index1=1 (42), index2=2 (-21). 42 > -21, direction=1 (ASCENDING). Swap.
    expected_arr = [12, -21, 42, 1]
    comp_and_swap(arr, 1, 2, 1)
    assert arr == expected_arr

def test_comp_and_swap_descending_swap():
    """Test comp_and_swap when direction is 0 (DESCENDING) and array[index1] < array[index2]."""
    # FIX: Testing the second branch of the comparison logic for direction=0.
    arr = [12, 42, -21, 1]
    # Expected: index1=1 (42), index2=2 (-21). 42 is NOT < -21. No swap expected.
    expected_arr = [12, 42, -21, 1]
    comp_and_swap(arr, 1, 2, 0)
    assert arr == expected_arr

def test_comp_and_swap_no_swap_ascending():
    """Test comp_and_swap when direction is 1 (ASCENDING) and array[index1] <= array[index2]."""
    # FIX: Testing the case where no swap should occur for direction=1.
    arr = [1, 5, 3]
    # index1=0 (1), index2=1 (5). 1 is not > 5. No swap.
    expected_arr = [1, 5, 3]
    comp_and_swap(arr, 0, 1, 1)
    assert arr == expected_arr

def test_comp_and_swap_no_swap_descending():
    """Test comp_and_swap when direction is 0 (DESCENDING) and array[index1] >= array[index2]."""
    # FIX: Testing the case where no swap should occur for direction=0.
    arr = [5, 1, 3]
    # index1=0 (5), index2=1 (1). 5 is not < 1. No swap.
    expected_arr = [5, 1, 3]
    comp_and_swap(arr, 0, 1, 0)
    assert arr == expected_arr

def test_comp_and_swap_boundary_case_equal_values():
    """Test comp_and_swap when values at indices are equal."""
    # FIX: Testing the boundary condition where array[index1] == array[index2].
    arr = [5, 5, 1]
    # Direction 1 (ASCENDING): 5 is not > 5. No swap.
    expected_arr_1 = [5, 5, 1]
    comp_and_swap(arr, 0, 1, 1)
    assert arr == expected_arr_1

    # Direction 0 (DESCENDING): 5 is not < 5. No swap.
    expected_arr_0 = [5, 5, 1]
    comp_and_swap(arr, 0, 1, 0)
    assert arr == expected_arr_0

def test_bitonic_merge_ascending():
    """Test bitonic_merge when direction is 1 (ASCENDING)."""
    # FIX: Testing the first doctest case for bitonic_merge.
    arr = [12, 42, -21, 1]
    # Expected: [-21, 1, 12, 42]
    bitonic_merge(arr, 0, 4, 1)
    assert arr == [-21, 1, 12, 42]

def test_bitonic_merge_descending():
    """Test bitonic_merge when direction is 0 (DESCENDING)."""
    # FIX: