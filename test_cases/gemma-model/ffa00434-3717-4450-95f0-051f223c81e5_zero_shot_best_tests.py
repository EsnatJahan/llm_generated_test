import pytest
from source_module import last_occurrence

def test_last_occurrence_element_at_end():
    """Test case where the query element is the last element of the array."""
    array = [2, 5, 8, 8, 8, 10]
    query = 10
    # Expected index is 5
    assert last_occurrence(array, query) == 5

def test_last_occurrence_element_repeated_at_end():
    """Test case where the query element is repeated at the end of the array."""
    array = [1, 2, 3, 3, 3]
    query = 3
    # Expected index is 4
    assert last_occurrence(array, query) == 4

def test_last_occurrence_element_repeated_in_middle():
    """Test case where the query element appears multiple times in the middle."""
    array = [1, 2, 3, 3, 3, 4, 5]
    query = 3
    # Expected index is 4
    assert last_occurrence(array, query) == 4

def test_last_occurrence_element_not_present():
    """Test case where the query element is not present in the array."""
    array = [1, 3, 5, 7, 9]
    query = 4
    # The function logic doesn't explicitly define return for not found, 
    # but based on the structure, it should terminate without returning if not found.
    # Let's trace:
    # If query=4, array[mid] <= 4 will keep moving low up. high will eventually become less than low.
    # If the loop terminates without finding the condition, it implicitly returns None in Python, 
    # but the function signature implies an integer return. We must check the actual behavior.
    # Based on the provided code, if the condition is never met, the function implicitly returns None.
    assert last_occurrence(array, query) is None

def test_last_occurrence_single_element_array_found():
    """Test case for an array with a single element where the query matches."""
    array = [5]
    query = 5
    # Expected index is 0
    assert last_occurrence(array, query) == 0

def test_last_occurrence_single_element_array_not_found():
    """Test case for an array with a single element where the query does not match."""
    array = [5]
    query = 1
    # Expected result is None
    assert last_occurrence(array, query) is None

def test_last_occurrence_query_is_first_element():
    """Test case where the query element is the first element."""
    array = [2, 5, 8, 8, 8, 10]
    query = 2
    # Expected index is 0
    assert last_occurrence(array, query) == 0

def test_last_occurrence_query_is_not_last_occurrence():
    """Test case where the query element exists but is not the last occurrence."""
    array = [1, 3, 3, 5]
    query = 3
    # Expected index is 2
    assert last_occurrence(array, query) == 2

def test_last_occurrence_array_with_duplicates_and_query_is_first_occurrence():
    """Test case where the query element exists, but we test a case where the logic might fail if it only finds the first occurrence."""
    array = [1, 1, 2, 3, 3]
    query = 1
    # Expected index is 1
    assert last_occurrence(array, query) == 1

def test_last_occurrence_empty_array():
    """Test case for an empty input array."""
    array = []
    query = 5
    # Expected result is None
    assert last_occurrence(array, query) is None

def test_last_occurrence_array_with_all_same_elements():
    """Test case where all elements in the array are the same."""
    array = [7, 7, 7, 7]
    query = 7
    # Expected index is 3
    assert last_occurrence(array, query) == 3