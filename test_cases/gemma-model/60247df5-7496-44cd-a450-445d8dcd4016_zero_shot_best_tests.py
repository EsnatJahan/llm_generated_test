import pytest
from source_module import search_insert

def test_search_insert_target_found_in_middle():
    """Test case where the target value is present in the array."""
    array = [1, 3, 5, 6]
    val = 5
    # Expected: Index of 5 is 2
    assert search_insert(array, val) == 2

def test_search_insert_target_found_at_start():
    """Test case where the target value is the first element."""
    array = [1, 3, 5, 6]
    val = 1
    # Expected: Index of 1 is 0
    assert search_insert(array, val) == 0

def test_search_insert_target_found_at_end():
    """Test case where the target value is the last element."""
    array = [1, 3, 5, 6]
    val = 6
    # Expected: Index of 6 is 3
    assert search_insert(array, val) == 3

def test_search_insert_target_not_present_in_middle():
    """Test case where the target value should be inserted in the middle."""
    array = [1, 3, 5, 6]
    val = 2
    # Expected: Insertion point is index 1 (between 1 and 3)
    assert search_insert(array, val) == 1

def test_search_insert_target_smaller_than_all():
    """Test case where the target value is smaller than the smallest element."""
    array = [1, 3, 5, 6]
    val = 0
    # Expected: Insertion point is index 0
    assert search_insert(array, val) == 0

def test_search_insert_target_larger_than_all():
    """Test case where the target value is larger than the largest element."""
    array = [1, 3, 5, 6]
    val = 7
    # Expected: Insertion point is index 4 (len(array))
    assert search_insert(array, val) == 4

def test_search_insert_empty_array():
    """Test case with an empty input array."""
    array = []
    val = 5
    # Expected: Insertion point is index 0
    assert search_insert(array, val) == 0

def test_search_insert_single_element_array_found():
    """Test case with a single element array where the target is found."""
    array = [10]
    val = 10
    # Expected: Index 0
    assert search_insert(array, val) == 0

def test_search_insert_single_element_array_not_found_smaller():
    """Test case with a single element array where the target is smaller."""
    array = [10]
    val = 5
    # Expected: Insertion point is index 0
    assert search_insert(array, val) == 0

def test_search_insert_single_element_array_not_found_larger():
    """Test case with a single element array where the target is larger."""
    array = [10]
    val = 15
    # Expected: Insertion point is index 1
    assert search_insert(array, val) == 1