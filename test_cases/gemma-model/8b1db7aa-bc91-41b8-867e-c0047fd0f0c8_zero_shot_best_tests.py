import pytest
from source_module import *

def test_compare_increasing_order():
    """Test the compare function when sorting in increasing order (reverse=False)."""
    arr = [1, 2, 3, 4, 5, 6]
    # The compare function modifies the array in place and returns it.
    # For reverse=False, it should sort in ascending order.
    expected = [1, 2, 3, 4, 5, 6]
    result = compare(arr, reverse=False)
    assert result == expected
    assert arr == expected # Check in-place modification

def test_compare_decreasing_order():
    """Test the compare function when sorting in decreasing order (reverse=True)."""
    arr = [1, 2, 3, 4, 5, 6]
    # For reverse=True, it should sort in descending order.
    expected = [6, 5, 4, 3, 2, 1]
    result = compare(arr, reverse=True)
    assert result == expected
    assert arr == expected # Check in-place modification

def test_compare_odd_length_array_behavior():
    """Test the compare function with an odd length array (should still work based on implementation)."""
    # Note: The implementation relies on n = len(arr)//2, which handles odd lengths by truncating.
    arr = [3, 1, 2]
    # n = 3 // 2 = 1
    # i = 0: compare arr[0] (3) and arr[1] (1). reverse=False (increasing). 3 > 1 is True. reverse != (True) is False. No swap. arr=[3, 1, 2]
    expected = [3, 1, 2]
    result = compare(arr, reverse=False)
    assert result == expected
    assert arr == expected

    # Test reverse=True
    arr_rev = [3, 1, 2]
    # i = 0: compare arr[0] (3) and arr[1] (1). reverse=True (decreasing). 3 > 1 is True. reverse != (True) is False. No swap. arr=[3, 1, 2]
    expected_rev = [3, 1, 2]
    result_rev = compare(arr_rev, reverse=True)
    assert result_rev == expected_rev
    assert arr_rev == expected_rev


def test_bitonic_merge_base_case_empty():
    """Test bitonic_merge with an empty list."""
    arr = []
    expected = []
    result = bitonic_merge(arr, reverse=False)
    assert result == expected

def test_bitonic_merge_base_case_single_element():
    """Test bitonic_merge with a single-element list."""
    arr = [5]
    expected = [5]
    result = bitonic_merge(arr, reverse=False)
    assert result == expected

def test_bitonic_merge_simple_increasing():
    """Test bitonic_merge on a small array sorted increasingly."""
    arr = [1, 2, 3, 4]
    # n=4. compare([1, 2], True) -> [2, 1]. compare([3, 4], False) -> [3, 4].
    # Merge([2, 1], False) + Merge([3, 4], False)
    # Merge([2, 1], False): compare([2, 1], False) -> [1, 2]. Merge([1, 2], False) -> [1, 2]
    # Merge([3, 4], False): compare([3, 4], False) -> [3, 4]. Merge([3, 4], False) -> [3, 4]
    # Result: [1, 2, 3, 4]
    expected = [1, 2, 3, 4]
    result = bitonic_merge(arr, reverse=False)
    assert result == expected

def test_bitonic_merge_simple_decreasing():
    """Test bitonic_merge on a small array sorted decreasingly."""
    arr = [4, 3, 2, 1]
    # n=4. compare([4, 3], True) -> [4,

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import bitonic_sort

def test_bitonic_sort_raises_value_error_for_non_power_of_two():
    """
    FIX: Test the explicit check for power of two size, which raises ValueError.
    This covers the branch where n is not a power of two.
    """
    # Input size 3 is not a power of two
    arr = [1, 2, 3]
    with pytest.raises(ValueError, match="the size of input should be power of two"):
        bitonic_sort(arr)

def test_bitonic_sort_base_case_empty_array():
    """
    FIX: Test the base case where the input array is empty (n=0).
    This covers the initial check `if n <= 1: return arr`.
    """
    arr = []
    expected = []
    result = bitonic_sort(arr)
    assert result == expected

def test_bitonic_sort_base_case_single_element():
    """
    FIX: Test the base case where the input array has a single element (n=1).
    This covers the initial check `if n <= 1: return arr`.
    """
    arr = [42]
    expected = [42]
    result = bitonic_sort(arr)
    assert result == expected

def test_bitonic_sort_increasing_order_correctness():
    """
    FIX: Test the main functionality for increasing order (reverse=True).
    This covers the path where the sort should result in an ascending array.
    """
    # Input size 4 (power of 2)
    arr = [3, 1, 2, 4]
    expected = [1, 2, 3, 4]
    result = bitonic_sort(arr, reverse=True)
    assert result == expected

def test_bitonic_sort_decreasing_order_correctness():
    """
    FIX: Test the main functionality for decreasing order (reverse=False).
    This covers the path where the sort should result in a descending array.
    """
    # Input size 4 (power of 2)
    arr = [4, 3, 2, 1]
    expected = [4, 3, 2, 1]
    result = bitonic_sort(arr, reverse=False)
    assert result == expected

def test_bitonic_sort_with_duplicates_increasing():
    """
    FIX: Test sorting with duplicate elements in increasing order.
    This ensures stability/correctness when duplicates are present.
    """
    # Input size 4 (power of 2)
    arr = [3, 1, 3, 2]
    expected = [1, 2, 3, 3]
    result = bitonic_sort(arr, reverse=True)
    assert result == expected

def test_bitonic_sort_with_duplicates_decreasing():
    """
    FIX: Test sorting with duplicate elements in decreasing order.
    This ensures correctness when duplicates are present in reverse order.
    """
    # Input size 4 (power of 2)
    arr = [4, 1, 3, 3]
    expected = [4, 3, 3, 1]
    result = bitonic_sort(arr, reverse=False)
    assert result == expected

def test_bitonic_sort_larger_power_of_two():
    """
    FIX: Test a slightly larger power of two (n=8) to ensure recursive calls work correctly.
    This covers deeper recursion paths.
    """
    # Input size 8 (power of 2)
    arr = [8, 6, 4, 2, 1, 3, 5, 7]
    expected = [1, 2, 3, 4, 5, 6, 7, 8]
    result = bitonic_sort(arr, reverse=True)
    assert result == expected

def test_bitonic_sort_larger_power_of_two_decreasing():
    """
    FIX: Test a slightly larger power of two (n=8) for decreasing order.
    This covers the other recursive path.
    """
    # Input size 8 (power of 2)