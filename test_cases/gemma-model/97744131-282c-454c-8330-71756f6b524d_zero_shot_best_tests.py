import pytest
from source_module import *

def test_comb_sort_empty_list():
    """Test comb_sort with an empty list."""
    arr = []
    expected = []
    result = comb_sort(arr)
    assert result == expected

def test_comb_sort_already_sorted_list():
    """Test comb_sort with an already sorted list."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = comb_sort(arr)
    assert result == expected

def test_comb_sort_reverse_sorted_list():
    """Test comb_sort with a reverse sorted list (worst case scenario)."""
    arr = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = comb_sort(arr)
    assert result == expected

def test_comb_sort_list_with_duplicates():
    """Test comb_sort with a list containing duplicate elements."""
    arr = [3, 1, 3, 2, 1]
    expected = [1, 1, 2, 3, 3]
    result = comb_sort(arr)
    assert result == expected

def test_comb_sort_list_with_negative_numbers():
    """Test comb_sort with a list containing negative numbers."""
    arr = [-5, 1, -2, 4, 0]
    expected = [-5, -2, 0, 1, 4]
    result = comb_sort(arr)
    assert result == expected

def test_comb_sort_list_with_single_element():
    """Test comb_sort with a list containing only one element."""
    arr = [42]
    expected = [42]
    result = comb_sort(arr)
    assert result == expected

def test_comb_sort_list_with_two_elements_unsorted():
    """Test comb_sort with a list containing two unsorted elements."""
    arr = [2, 1]
    expected = [1, 2]
    result = comb_sort(arr)
    assert result == expected

def test_comb_sort_list_with_two_elements_sorted():
    """Test comb_sort with a list containing two sorted elements."""
    arr = [1, 2]
    expected = [1, 2]
    result = comb_sort(arr)
    assert result == expected

def test_swap_function_basic():
    """Test the swap function with two distinct indices."""
    arr = [10, 20, 30]
    swap(0, 2)
    assert arr == [30, 20, 10]

def test_swap_function_same_index():
    """Test the swap function when indices are the same (should result in no change)."""
    arr = [10, 20, 30]
    swap(1, 1)
    assert arr == [10, 20, 30]

def test_swap_function_swap_first_and_last():
    """Test the swap function swapping the first and last elements."""
    arr = [1, 2, 3, 4]
    swap(0, 3)
    assert arr == [4, 2, 3, 1]

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import comb_sort

def test_comb_sort_with_large_list():
    # FIX: Test with a larger, randomly ordered list to ensure the sorting logic holds up
    # for a more complex scenario than the small examples.
    arr = [5, 1, 4, 2, 8, 3, 7, 6]
    expected = [1, 2, 3, 4, 5, 6, 7, 8]
    result = comb_sort(arr.copy())
    assert result == expected

def test_comb_sort_list_with_all_same_elements():
    # FIX: Test an edge case where all elements are identical. This checks if the loop terminates correctly
    # when no swaps are needed.
    arr = [5, 5, 5, 5, 5]
    expected = [5, 5, 5, 5, 5]
    result = comb_sort(arr.copy())
    assert result == expected

def test_comb_sort_list_with_negative_numbers():
    # FIX: Test the handling of negative numbers to ensure comparisons work correctly.
    arr = [-5, 1, -2, 4, 0]
    expected = [-5, -2, 0, 1, 4]
    result = comb_sort(arr.copy())
    assert result == expected

def test_comb_sort_list_with_large_range():
    # FIX: Test a list with a large range of values to stress the gap shrinking mechanism.
    arr = [100, 1, 50, 2, 99, 3]
    expected = [1, 2, 3, 50, 99, 100]
    result = comb_sort(arr.copy())
    assert result == expected

def test_comb_sort_list_with_duplicates_and_negative():
    # FIX: Test a complex case involving duplicates and negative numbers simultaneously.
    arr = [-3, 1, -3, 4, 1]
    expected = [-3, -3, 1, 1, 4]
    result = comb_sort(arr.copy())
    assert result == expected

def test_comb_sort_list_with_single_element():
    # FIX: Re-verify the single-element case, ensuring it handles the initial gap calculation correctly.
    arr = [42]
    expected = [42]
    result = comb_sort(arr.copy())
    assert result == expected

def test_comb_sort_list_with_two_elements_sorted():
    # FIX: Explicitly test the case where two elements are already sorted (boundary condition for gap shrinking).
    arr = [1, 5]
    expected = [1, 5]
    result = comb_sort(arr.copy())
    assert result == expected

def test_comb_sort_list_with_two_elements_unsorted():
    # FIX: Re-verify the basic unsorted two-element case.
    arr = [5, 1]
    expected = [1, 5]
    result = comb_sort(arr.copy())
    assert result == expected

def test_comb_sort_list_with_many_elements_random():
    # FIX: Test a moderately large list to ensure the O(N^2) behavior is correct and the loop terminates.
    import random
    N = 20
    arr = [random.randint(0, 1000) for _ in range(N)]
    expected = sorted(arr)
    result = comb_sort(arr.copy())
    assert result == expected

def test_comb_sort_list_with_large_gap_initial():
    # FIX: Test a list where the initial gap (N) is large, forcing the first pass to be significant.
    arr = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    result = comb_sort(arr.copy())
    assert result == expected