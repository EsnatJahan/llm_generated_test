import pytest
from source_module import max_sliding_window
import collections

def test_max_sliding_window_basic_case():
    """Test max_sliding_window with a standard array and window size."""
    arr = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    # Windows: [1, 3, -1] -> 3; [3, -1, -3] -> 3; [-1, -3, 5] -> 5; [-3, 5, 3] -> 5; [5, 3, 6] -> 6; [3, 6, 7] -> 7
    expected = [3, 3, 5, 5, 6, 7]
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_k_equals_one():
    """Test max_sliding_window when k is 1 (should return the array itself)."""
    arr = [10, 20, 5, 15]
    k = 1
    expected = [10, 20, 5, 15]
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_k_equals_length_of_array():
    """Test max_sliding_window when k equals the length of the array."""
    arr = [1, 2, 3, 4, 5]
    k = 5
    # Only one window: [1, 2, 3, 4, 5] -> 5
    expected = [5]
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_all_decreasing():
    """Test case where the array is strictly decreasing."""
    arr = [5, 4, 3, 2, 1]
    k = 3
    # Windows: [5, 4, 3] -> 5; [4, 3, 2] -> 4; [3, 2, 1] -> 3
    expected = [5, 4, 3]
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_all_increasing():
    """Test case where the array is strictly increasing."""
    arr = [1, 2, 3, 4, 5]
    k = 3
    # Windows: [1, 2, 3] -> 3; [2, 3, 4] -> 4; [3, 4, 5] -> 5
    expected = [3, 4, 5]
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_with_duplicates():
    """Test case involving duplicate elements."""
    arr = [1, 3, 3, 2, 5, 5]
    k = 3
    # Windows: [1, 3, 3] -> 3; [3, 3, 2] -> 3; [3, 2, 5] -> 5; [2, 5, 5] -> 5
    expected = [3, 3, 5, 5]
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_single_element_array():
    """Test case with an array containing only one element."""
    arr = [42]
    k = 1
    expected = [42]
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_empty_array():
    """Test case with an empty input array."""
    arr = []
    k = 2
    expected = []
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_k_larger_than_array():
    """Test case where k is larger than the array length."""
    arr = [1, 2, 3]
    k = 5
    expected = []
    assert max_sliding_window(arr, k) == expected

def test_max_sliding_window_negative_numbers():
    """Test case involving negative numbers."""