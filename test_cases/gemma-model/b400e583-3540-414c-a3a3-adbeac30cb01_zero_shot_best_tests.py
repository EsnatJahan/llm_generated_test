from collections.abc import Sequence
import pytest
from source_module import max_subarray_sum

def test_max_subarray_sum_positive_numbers():
    """Tests the function with an array containing only positive numbers."""
    arr = [2, 8, 9]
    expected = 19.0
    assert max_subarray_sum(arr) == expected

def test_max_subarray_sum_with_zeros():
    """Tests the function with an array containing zeros."""
    arr = [0, 0]
    expected = 0.0
    assert max_subarray_sum(arr) == expected

def test_max_subarray_sum_with_negative_and_positive():
    """Tests the function with a mix of positive and negative numbers."""
    arr = [-1.0, 0.0, 1.0]
    expected = 1.0
    assert max_subarray_sum(arr) == expected

def test_max_subarray_sum_with_mixed_sequence():
    """Tests the function with a sequence containing positive and negative numbers."""
    arr = [1, 2, 3, 4, -2]
    expected = 10.0
    assert max_subarray_sum(arr) == expected

def test_max_subarray_sum_complex_case():
    """Tests the function with a complex array from the docstring example."""
    arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    expected = 6.0
    assert max_subarray_sum(arr) == expected

def test_max_subarray_sum_with_negative_dominant():
    """Tests the function where the maximum sum comes from a single large positive element."""
    arr = [2, 3, -9, 8, -2]
    expected = 8.0
    assert max_subarray_sum(arr) == expected

def test_max_subarray_sum_all_negative_numbers_no_empty():
    """Tests the function when all numbers are negative and allow_empty_subarrays is False."""
    arr = [-2, -3, -1, -4, -6]
    # Kadane's algorithm should return the largest single element if all are negative
    expected = -1.0
    assert max_subarray_sum(arr) == expected

def test_max_subarray_sum_all_negative_numbers_with_empty_allowed():
    """Tests the function when all numbers are negative and allow_empty_subarrays is True."""
    arr = [-2, -3, -1, -4, -6]
    expected = 0.0
    assert max_subarray_sum(arr, allow_empty_subarrays=True) == expected

def test_max_subarray_sum_empty_array():
    """Tests the edge case where the input array is empty."""
    arr = []
    expected = 0.0
    assert max_subarray_sum(arr) == expected

def test_max_subarray_sum_empty_array_with_empty_allowed():
    """Tests the edge case where the input array is empty and allow_empty_subarrays is True."""
    arr = []
    expected = 0.0
    assert max_subarray_sum(arr, allow_empty_subarrays=True) == expected

def test_max_subarray_sum_single_element():
    """Tests the function with a single element array."""
    arr = [42.0]
    expected = 42.0
    assert max_subarray_sum(arr) == expected

def test_max_subarray_sum_with_zero_and_negatives():
    """Tests a case involving zeros and negative numbers."""
    arr = [-5, 0, 3, -2, 1]
    # Subarray [0, 3, -2, 1] sums to 2. Subarray [3] sums to 3. Max is 3.
    expected = 3.0
    assert max_subarray_sum(arr) == expected

def test_max_subarray_sum_with_negative_start():
    """Tests a case where the maximum sum starts after a negative prefix."""
    arr = [-10, 5, 1, 2]
    expected = 8.0  # Subarray [5, 1, 2]
    assert max_subarray_sum(arr) == expected