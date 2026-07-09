from __future__ import annotations
import pytest
from source_module import comp_and_swap, bitonic_merge, bitonic_sort

def test_comp_and_swap_ascending_swap():
    """Tests comp_and_swap when direction is ASCENDING (1) and array[index1] > array[index2]."""
    arr = [12, 42, -21, 1]
    # Expected: comp_and_swap(arr, 1, 2, 1) -> [12, -21, 42, 1]
    comp_and_swap(arr, 1, 2, 1)
    assert arr == [12, -21, 42, 1]

def test_comp_and_swap_descending_swap():
    """Tests comp_and_swap when direction is DESCENDING (0) and array[index1] < array[index2]."""
    arr = [12, 42, -21, 1]
    # Expected: comp_and_swap(arr, 1, 2, 0) -> [12, 42, -21, 1]
    comp_and_swap(arr, 1, 2, 0)
    assert arr == [12, 42, -21, 1]

def test_comp_and_swap_ascending_no_swap():
    """Tests comp_and_swap when direction is ASCENDING (1) and array[index1] <= array[index2]."""
    arr = [1, 5, 10]
    # index1=0, index2=1 (1 <= 5). No swap expected.
    original_arr = list(arr)
    comp_and_swap(arr, 0, 1, 1)
    assert arr == original_arr

def test_comp_and_swap_descending_no_swap():
    """Tests comp_and_swap when direction is DESCENDING (0) and array[index1] >= array[index2]."""
    arr = [10, 5, 1]
    # index1=0, index2=1 (10 >= 5). No swap expected.
    original_arr = list(arr)
    comp_and_swap(arr, 0, 1, 0)
    assert arr == original_arr

def test_comp_and_swap_boundary_case_equal_values():
    """Tests comp_and_swap when values are equal."""
    arr = [5, 5, 5]
    original_arr = list(arr)
    # Direction 1 (Ascending): 5 > 5 is False. No swap.
    comp_and_swap(arr, 0, 1, 1)
    assert arr == original_arr
    # Direction 0 (Descending): 5 < 5 is False. No swap.
    comp_and_swap(arr, 0, 1, 0)
    assert arr == original_arr

def test_comp_and_swap_cross_array_swap():
    """Tests comp_and_swap with indices far apart."""
    arr = [100, 1, 50, 2]
    # Direction 1 (Ascending): index1=0 (100), index2=3 (2). 100 > 2, so swap.
    comp_and_swap(arr, 0, 3, 1)
    assert arr == [2, 1, 50, 100]

def test_bitonic_merge_ascending():
    """Tests bitonic_merge with direction = 1 (Ascending) based on doctest."""
    arr = [12, 42, -21, 1]
    # Expected: bitonic_merge(arr, 0, 4, 1) -> [-21, 1, 12, 42]
    bitonic_merge(arr, 0, 4, 1)
    assert arr == [-21, 1, 12, 42]

def test_bitonic_merge_descending():
    """Tests bitonic_merge with direction = 0 (Descending) based on doctest."""
    arr = [12, 42, -21, 1]
    # Expected: bitonic_merge(arr, 0, 4, 0) -> [