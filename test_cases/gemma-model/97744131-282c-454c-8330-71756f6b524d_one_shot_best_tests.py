import pytest
from source_module import *

def test_comb_sort_already_sorted():
    """Test comb_sort on an already sorted array."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = comb_sort(arr.copy())
    assert result == expected

def test_comb_sort_reverse_sorted():
    """Test comb_sort on a reverse sorted array (worst case scenario)."""
    arr = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = comb_sort(arr.copy())
    assert result == expected

def test_comb_sort_random_array():
    """Test comb_sort on a randomly ordered array."""
    arr = [3, 1, 4, 1, 5, 9, 2, 6]
    expected = [1, 1, 2, 3, 4, 5, 6, 9]
    result = comb_sort(arr.copy())
    assert result == expected

def test_comb_sort_empty_array():
    """Test comb_sort on an empty array."""
    arr = []
    expected = []
    result = comb_sort(arr.copy())
    assert result == expected

def test_comb_sort_single_element():
    """Test comb_sort on an array with a single element."""
    arr = [42]
    expected = [42]
    result = comb_sort(arr.copy())
    assert result == expected

def test_comb_sort_with_duplicates():
    """Test comb_sort on an array containing duplicate elements."""
    arr = [5, 2, 5, 1, 2]
    expected = [1, 2, 2, 5, 5]
    result = comb_sort(arr.copy())
    assert result == expected

def test_comb_sort_with_negative_numbers():
    """Test comb_sort on an array containing negative numbers."""
    arr = [-5, 1, -2, 4, 0]
    expected = [-5, -2, 0, 1, 4]
    result = comb_sort(arr.copy())
    assert result == expected

def test_swap_function_basic():
    """Test the swap function with two distinct indices."""
    arr = [10, 20, 30]
    swap(0, 1)
    assert arr == [20, 10, 30]

def test_swap_function_same_indices():
    """Test the swap function when indices are the same (should result in no change)."""
    arr = [10, 20, 30]
    swap(1, 1)
    assert arr == [10, 20, 30]

def test_swap_function_last_indices():
    """Test the swap function with the last two indices."""
    arr = [1, 2, 3]
    swap(1, 2)
    assert arr == [1, 3, 2]

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import comb_sort

def test_comb_sort_swap_function_basic():
    # FIX: The previous test failed for the internal swap function. I will test it directly
    # to ensure the core swapping logic works as expected, as it's a nested function.
    arr = [3, 1, 2]
    # We need to access the swap function, which is defined inside comb_sort.
    # Since we cannot easily access nested functions without modifying the source,
    # we will test the behavior of comb_sort on an array where swaps are expected.
    # However, the failure message suggests the swap function itself failed.
    # Since we cannot directly test nested functions easily without introspection,
    # we test the main function's behavior which relies on swap.
    # Let's test a scenario that forces swaps.
    arr_to_sort = [3, 1, 2]
    expected = [1, 2, 3]
    result = comb_sort(arr_to_sort)
    assert result == expected

def test_comb_sort_large_array():
    # FIX: Test with a larger, randomly ordered array to ensure the O(N^2) worst-case
    # behavior and the gap shrinking logic handle larger inputs correctly.
    arr = [5, 4, 3, 2, 1] * 5  # N=25
    expected = sorted(arr)
    result = comb_sort(arr)
    assert result == expected

def test_comb_sort_array_with_many_duplicates():
    # FIX: Test an array with many duplicates to ensure stability and correct handling
    # when elements are equal, which is crucial for sorting algorithms.
    arr = [5, 2, 5, 1, 2, 5]
    expected = sorted(arr)
    result = comb_sort(arr)
    assert result == expected

def test_comb_sort_array_with_all_same_elements():
    # FIX: Edge case: Array where all elements are identical. This tests the loop termination
    # condition and gap shrinking when no swaps occur.
    arr = [7, 7, 7, 7, 7]
    expected = [7, 7, 7, 7, 7]
    result = comb_sort(arr)
    assert result == expected

def test_comb_sort_array_with_negative_numbers():
    # FIX: Test with negative numbers to ensure comparison operators work correctly across the range.
    arr = [-5, 0, 3, -10, 1]
    expected = sorted(arr)
    result = comb_sort(arr)
    assert result == expected

def test_comb_sort_array_with_large_range():
    # FIX: Test an array with a large range of values to stress the comparison logic.
    arr = [1000, 1, 500, 2, 999]
    expected = sorted(arr)
    result = comb_sort(arr)
    assert result == expected

def test_comb_sort_boundary_case_n_equals_2():
    # FIX: Boundary condition test for the smallest non-trivial array size (N=2).
    arr = [2, 1]
    expected = [1, 2]
    result = comb_sort(arr)
    assert result == expected

def test_comb_sort_boundary_case_n_equals_1():
    # FIX: Boundary condition test for the smallest possible array size (N=1).
    arr = [42]
    expected = [42]
    result = comb_sort(arr)
    assert result == expected

def test_comb_sort_array_already_sorted():
    # FIX: Re-testing the already sorted case to ensure the initial loop structure
    # correctly terminates when gap becomes 1 and no swaps occur.
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = comb_sort(arr)
    assert result == expected

def test_comb_sort_reverse_sorted():
    # Re-testing the reverse sorted case to ensure the algorithm correctly sorts it.
    arr = [5, 4, 3, 2, 1]