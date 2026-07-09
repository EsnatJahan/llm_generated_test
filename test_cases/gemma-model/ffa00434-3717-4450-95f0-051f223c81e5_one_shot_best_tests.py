import pytest
from source_module import last_occurrence

def test_last_occurrence_element_at_end():
    """Test case where the query element is the last element of the array."""
    array = [2, 5, 8, 8, 8, 10]
    query = 10
    # Expected index is 5
    assert last_occurrence(array, query) == 5

def test_last_occurrence_element_in_middle():
    """Test case where the query element appears multiple times in the middle."""
    array = [2, 5, 8, 8, 8, 10]
    query = 8
    # Expected index is 4
    assert last_occurrence(array, query) == 4

def test_last_occurrence_element_at_start():
    """Test case where the query element is the first element of the array."""
    array = [2, 2, 5, 8, 8, 10]
    query = 2
    # Expected index is 1
    assert last_occurrence(array, query) == 1

def test_last_occurrence_element_not_present():
    """Test case where the query element is not present in the array."""
    array = [2, 5, 8, 10]
    query = 3
    # The logic seems to implicitly handle this by failing to find a match,
    # but we must trace the binary search logic.
    # If query=3:
    # low=0, high=3, mid=1 (array[1]=5). 5 > 3, high=0.
    # low=0, high=0, mid=0 (array[0]=2). 2 <= 3, low=1.
    # low=1, high=0. Loop terminates. Returns None implicitly if not found.
    # Based on the provided code structure, if the loop terminates without returning,
    # it implicitly returns None. We test for None.
    assert last_occurrence(array, query) is None

def test_last_occurrence_array_with_all_same_elements():
    """Test case where all elements in the array are the same."""
    array = [5, 5, 5, 5, 5]
    query = 5
    # Expected index is 4
    assert last_occurrence(array, query) == 4

def test_last_occurrence_array_with_duplicates_and_query_is_duplicate():
    """Test case where the query is a duplicate and not the last occurrence."""
    array = [1, 2, 2, 2, 5]
    query = 2
    # Expected index is 3
    assert last_occurrence(array, query) == 3

def test_last_occurrence_array_with_duplicates_and_query_is_first_occurrence():
    """Test case where the query is a duplicate but the first occurrence."""
    array = [1, 2, 2, 2, 5]
    query = 1
    # Expected index is 0
    assert last_occurrence(array, query) == 0

def test_last_occurrence_single_element_array_match():
    """Test case for an array with a single element matching the query."""
    array = [42]
    query = 42
    # Expected index is 0
    assert last_occurrence(array, query) == 0

def test_last_occurrence_single_element_array_no_match():
    """Test case for an array with a single element not matching the query."""
    array = [42]
    query = 10
    # Expected result is None
    assert last_occurrence(array, query) is None

def test_last_occurrence_empty_array():
    """Test case for an empty input array."""
    array = []
    query = 5
    # Expected result is None (len(array)-1 would be -1, low=0, high=-1, loop doesn't run)
    assert last_occurrence(array, query) is None

def test_last_occurrence_array_with_negative_numbers():
    """Test case involving negative numbers."""
    array = [-10, -5, -5, 0, 10]
    query = -5
    # Expected index is 2
    assert last_occurrence(array, query) == 2