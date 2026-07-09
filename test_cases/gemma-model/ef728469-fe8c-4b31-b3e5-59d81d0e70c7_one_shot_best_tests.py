import pytest
from source_module import search_range

def test_search_range_target_found_middle():
    """Test case where the target is found in the middle of the array."""
    nums = [5, 7, 7, 8, 8, 8, 10]
    target = 8
    # Expected output based on example: [3, 5] (indices of the first and last 8)
    assert search_range(nums, target) == [3, 5]

def test_search_range_target_found_first_occurrence():
    """Test case where the target appears only once."""
    nums = [1, 3, 5, 7, 9]
    target = 5
    # Expected output: [2, 2]
    assert search_range(nums, target) == [2, 2]

def test_search_range_target_found_last_occurrence():
    """Test case where the target appears only once at the end."""
    nums = [1, 3, 5, 7, 9]
    target = 9
    # Expected output: [4, 4]
    assert search_range(nums, target) == [4, 4]

def test_search_range_target_not_found():
    """Test case where the target is not present in the array."""
    nums = [5, 7, 7, 8, 8, 8, 10]
    target = 11
    # Expected output: [-1, -1]
    assert search_range(nums, target) == [-1, -1]

def test_search_range_target_at_start():
    """Test case where the target is the first element."""
    nums = [2, 4, 6, 8]
    target = 2
    # Expected output: [0, 0]
    assert search_range(nums, target) == [0, 0]

def test_search_range_target_at_end():
    """Test case where the target is the last element."""
    nums = [2, 4, 6, 8]
    target = 8
    # Expected output: [3, 3]
    assert search_range(nums, target) == [3, 3]

def test_search_range_all_elements_same():
    """Test case where all elements are the same and the target matches."""
    nums = [5, 5, 5, 5, 5]
    target = 5
    # Expected output: [0, 4]
    assert search_range(nums, target) == [0, 4]

def test_search_range_empty_array():
    """Test case with an empty input array."""
    nums = []
    target = 5
    # Expected output: [-1, -1]
    assert search_range(nums, target) == [-1, -1]

def test_search_range_single_element_found():
    """Test case with a single element array where the target matches."""
    nums = [42]
    target = 42
    # Expected output: [0, 0]
    assert search_range(nums, target) == [0, 0]

def test_search_range_single_element_not_found():
    """Test case with a single element array where the target does not match."""
    nums = [42]
    target = 10
    # Expected output: [-1, -1]
    assert search_range(nums, target) == [-1, -1]

def test_search_range_target_smaller_than_min():
    """Test case where the target is smaller than the smallest element."""
    nums = [10, 20, 30]
    target = 5
    # Expected output: [-1, -1]
    assert search_range(nums, target) == [-1, -1]

def test_search_range_target_larger_than_max():
    """Test case where the target is larger than the largest element."""
    nums = [10, 20, 30]
    target = 35
    # Expected output: [-1, -1]
    assert search_range(nums, target) == [-1, -1]