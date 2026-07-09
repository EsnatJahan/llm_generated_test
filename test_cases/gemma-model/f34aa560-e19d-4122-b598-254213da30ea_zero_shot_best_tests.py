import pytest
from source_module import max_sliding_window
import collections

def test_max_sliding_window_basic_case():
    """Test with a standard array and window size."""
    arr = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    # Windows:
    # [1, 3, -1] -> max is 3
    # [3, -1, -3] -> max is 3
    # [-1, -3, 5] -> max is 5
    # [-3, 5, 3] -> max is 5
    # [5, 3, 6] -> max is 6
    # [3, 6, 7] -> max is 7
    expected = [3, 3, 5, 5, 6, 7]
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_k_equals_one():
    """Test case where window size k is 1."""
    arr = [1, 2, 3, 4, 5]
    k = 1
    # Each element is its own window maximum
    expected = [1, 2, 3, 4, 5]
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_k_equals_length_of_array():
    """Test case where window size k equals the length of the array."""
    arr = [1, 3, -1, -3, 5]
    k = 5
    # Only one window: [1, 3, -1, -3, 5] -> max is 5
    expected = [5]
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_decreasing_array():
    """Test case with a strictly decreasing array."""
    arr = [10, 9, 8, 7, 6]
    k = 3
    # [10, 9, 8] -> 10
    # [9, 8, 7] -> 9
    # [8, 7, 6] -> 8
    expected = [10, 9, 8]
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_increasing_array():
    """Test case with a strictly increasing array."""
    arr = [1, 2, 3, 4, 5]
    k = 3
    # [1, 2, 3] -> 3
    # [2, 3, 4] -> 4
    # [3, 4, 5] -> 5
    expected = [3, 4, 5]
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_with_duplicates():
    """Test case involving duplicate elements."""
    arr = [1, 3, 3, 2, 5, 5]
    k = 3
    # [1, 3, 3] -> 3
    # [3, 3, 2] -> 3
    # [3, 2, 5] -> 5
    # [2, 5, 5] -> 5
    expected = [3, 3, 5, 5]
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_with_negative_numbers():
    """Test case involving negative numbers."""
    arr = [-10, -5, -8, -2, -1]
    k = 3
    # [-10, -5, -8] -> -5
    # [-5, -8, -2] -> -2
    # [-8, -2, -1] -> -1
    expected = [-5, -2, -1]
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_edge_case_k_equals_two():
    """Test boundary condition where k=2."""
    arr = [1, 2, 1, 3, 2, 4]
    k = 2
    # [1, 2] -> 2
    # [2