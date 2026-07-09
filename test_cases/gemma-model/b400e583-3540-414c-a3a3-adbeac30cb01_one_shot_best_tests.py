import pytest
from source_module import max_subarray_sum
from collections.abc import Sequence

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

def test_max_subarray_sum_with_negatives_and_positives():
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
    """Tests the function with a complex array from the documentation."""
    arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    expected = 6.0
    assert max_subarray_sum(arr) == expected

def test_max_subarray_sum_with_negative_dominant():
    """Tests the function where the maximum sum comes from a single positive element."""
    arr = [2, 3, -9, 8, -2]
    expected = 8.0
    assert max_subarray_sum(arr) == expected

def test_max_subarray_sum_all_negative_numbers_default():
    """Tests the function with an array of all negative numbers (default allow_empty_subarrays=False)."""
    arr = [-2, -3, -1, -4, -6]
    # When allow_empty_subarrays is False, max_sum starts at -inf.
    # The result should be the largest (least negative) single element, which is -1.0
    # Let's trace:
    # max_sum = -inf, curr_sum = 0.0
    # num = -2: curr_sum = max(-2, 0 + -2) = -2. max_sum = max(-inf, -2) = -2.
    # num = -3: curr_sum = max(-3, -2 + -3) = -3. max_sum = max(-2, -3) = -2.
    # num = -1: curr_sum = max(-1, -3 + -1) = -1. max_sum = max(-2, -1) = -1.
    # num = -4: curr_sum = max(-4, -1 + -4) = -4. max_sum = max(-1, -4) = -1.
    # num = -6: curr_sum = max(-6, -4 + -6) = -6. max_sum = max(-1, -6) = -1.
    expected = -1.0
    assert max_subarray_sum(arr) == expected

def test_max_subarray_sum_all_negative_numbers_allow_empty():
    """Tests the function with an array of all negative numbers when allow_empty_subarrays=True."""
    arr = [-2, -3, -1, -4, -6]
    allow_empty = True
    expected = 0.0
    assert max_subarray_sum(arr, allow_empty_subarrays=allow_empty) == expected

def test_max_subarray_sum_empty_array():
    """Tests the function with an empty array, expecting 0 as per documentation."""
    arr = []
    expected = 0.0
    assert max_subarray_sum(arr) == expected

def test_max_subarray_sum_empty_array_allow_empty():
    """Tests the function with an empty array and allow_empty_subarrays=True, expecting 0."""
    arr = []
    allow_empty = True
    expected = 0.0