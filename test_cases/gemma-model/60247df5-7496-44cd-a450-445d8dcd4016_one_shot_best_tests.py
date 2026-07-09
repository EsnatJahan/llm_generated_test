import pytest
from source_module import search_insert

def test_search_insert_target_found_middle():
    """Test case where the target value is found in the array."""
    array = [1, 3, 5, 6]
    val = 5
    # Expected: index 2
    assert search_insert(array, val) == 2

def test_search_insert_target_found_first():
    """Test case where the target value is the first element."""
    array = [1, 3, 5, 6]
    val = 1
    # Expected: index 0
    assert search_insert(array, val) == 0

def test_search_insert_target_found_last():
    """Test case where the target value is the last element."""
    array = [1, 3, 5, 6]
    val = 6
    # Expected: index 3
    assert search_insert(array, val) == 3

def test_search_insert_target_not_present_insertion_in_middle():
    """Test case where the target value should be inserted in the middle."""
    array = [1, 3, 5, 6]
    val = 2
    # Expected: index 1 (between 1 and 3)
    assert search_insert(array, val) == 1

def test_search_insert_target_not_present_insertion_at_start():
    """Test case where the target value should be inserted at the beginning."""
    array = [1, 3, 5, 6]
    val = 0
    # Expected: index 0
    assert search_insert(array, val) == 0

def test_search_insert_target_not_present_insertion_at_end():
    """Test case where the target value should be inserted at the end."""
    array = [1, 3, 5, 6]
    val = 7
    # Expected: index 4 (len(array))
    assert search_insert(array, val) == 4

def test_search_insert_empty_array():
    """Test case with an empty input array."""
    array = []
    val = 5
    # Expected: index 0
    assert search_insert(array, val) == 0

def test_search_insert_single_element_array_target_smaller():
    """Test case with a single element array and target smaller than it."""
    array = [10]
    val = 5
    # Expected: index 0
    assert search_insert(array, val) == 0

def test_search_insert_single_element_array_target_larger():
    """Test case with a single element array and target larger than it."""
    array = [10]
    val = 15
    # Expected: index 1
    assert search_insert(array, val) == 1

def test_search_insert_array_with_duplicates():
    """Test case with an array containing duplicate elements."""
    array = [1, 3, 3, 5, 6]
    val = 3
    # When searching for 3, the binary search implementation should return the index of the first occurrence or an appropriate insertion point.
    # Tracing:
    # low=0, high=4, mid=2 (array[2]=3). val (3) is not > array[2] (3). high = 1.
    # low=0, high=1, mid=0 (array[0]=1). val (3) > array[0] (1). low = 1.
    # low=1, high=1, mid=1 (array[1]=3). val (3) is not > array[1] (3). high = 0.
    # low=1, high=0. Loop terminates. Returns low=1. (Index of the second 3)
    assert search_insert(array, val) == 1

def test_search_insert_array_with_duplicates_insertion_between():
    """Test case with duplicates where insertion point is between duplicates."""
    array = [1, 3, 3, 5, 6]
    val = 4
    # Tracing:
    # low=0, high=4, mid=2 (array[2]=3). val (4) > array[2] (3). low = 3