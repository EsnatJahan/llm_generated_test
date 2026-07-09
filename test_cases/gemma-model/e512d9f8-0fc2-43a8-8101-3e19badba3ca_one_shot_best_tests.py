import pytest
from source_module import max_sliding_window
import collections

def test_max_sliding_window_example_case():
    """Tests the provided example case from the docstring."""
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    expected = [3, 3, 5, 5, 6, 7]
    assert max_sliding_window(nums, k) == expected

def test_max_sliding_window_basic_case():
    """Tests a simple case with a small window."""
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 4
    # [1, 3, -1, -3] -> max=3
    # [3, -1, -3, 5] -> max=5
    # [-1, -3, 5, 3] -> max=5
    # [-3, 5, 3, 6] -> max=6
    # [5, 3, 6, 7] -> max=7
    expected = [3, 5, 5, 6, 7]
    assert max_sliding_window(nums, k) == expected

def test_max_sliding_window_k_equals_one():
    """Tests the edge case where k=1."""
    nums = [1, 2, 3, 4, 5]
    k = 1
    expected = [1, 2, 3, 4, 5]
    assert max_sliding_window(nums, k) == expected

def test_max_sliding_window_k_equals_length():
    """Tests the edge case where k equals the length of the array."""
    nums = [1, 2, 3, 4, 5]
    k = 5
    # Only one window: [1, 2, 3, 4, 5] -> max=5
    expected = [5]
    assert max_sliding_window(nums, k) == expected

def test_max_sliding_window_all_decreasing():
    """Tests a case where the array is strictly decreasing."""
    nums = [5, 4, 3, 2, 1]
    k = 3
    # [5, 4, 3] -> 5
    # [4, 3, 2] -> 4
    # [3, 2, 1] -> 3
    expected = [5, 4, 3]
    assert max_sliding_window(nums, k) == expected

def test_max_sliding_window_all_increasing():
    """Tests a case where the array is strictly increasing."""
    nums = [1, 2, 3, 4, 5]
    k = 3
    # [1, 2, 3] -> 3
    # [2, 3, 4] -> 4
    # [3, 4, 5] -> 5
    expected = [3, 4, 5]
    assert max_sliding_window(nums, k) == expected

def test_max_sliding_window_with_negative_numbers():
    """Tests a case involving negative numbers."""
    nums = [-10, -5, 0, 5, -2, 8]
    k = 3
    # [-10, -5, 0] -> 0
    # [-5, 0, 5] -> 5
    # [0, 5, -2] -> 5
    # [5, -2, 8] -> 8
    expected = [0, 5, 5, 8]
    assert max_sliding_window(nums, k) == expected

def test_max_sliding_window_empty_input():
    """Tests the edge case where the input list is empty."""
    nums = []
    k = 3
    # The function returns nums if nums is empty, which is []
    assert max_sliding_window(nums, k) == []

def test_max_sliding_window_k_larger_than_array():
    """Tests the edge case where k is larger than the length of nums."""
    nums = [1, 2]
    k = 5
    # The queue will fill up to