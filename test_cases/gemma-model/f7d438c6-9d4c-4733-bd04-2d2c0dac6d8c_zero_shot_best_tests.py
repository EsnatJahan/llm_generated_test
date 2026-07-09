import pytest
from source_module import linear_search

def test_linear_search_element_found_at_start():
    """Test linear_search when the query is the first element of the array."""
    array = [10, 20, 30, 40]
    query = 10
    expected_index = 0
    assert linear_search(array, query) == expected_index

def test_linear_search_element_found_in_middle():
    """Test linear_search when the query is in the middle of the array."""
    array = [10, 20, 30, 40]
    query = 30
    expected_index = 2
    assert linear_search(array, query) == expected_index

def test_linear_search_element_found_at_end():
    """Test linear_search when the query is the last element of the array."""
    array = [10, 20, 30, 40]
    query = 40
    expected_index = 3
    assert linear_search(array, query) == expected_index

def test_linear_search_element_not_found():
    """Test linear_search when the query is not present in the array."""
    array = [1, 2, 3, 4, 5]
    query = 99
    expected_index = -1
    assert linear_search(array, query) == expected_index

def test_linear_search_empty_array():
    """Test linear_search on an empty array."""
    array = []
    query = 5
    expected_index = -1
    assert linear_search(array, query) == expected_index

def test_linear_search_with_duplicates():
    """Test linear_search when the array contains duplicate elements."""
    array = [10, 20, 10, 40, 10]
    query = 10
    # It should return the index of the first occurrence
    expected_index = 0
    assert linear_search(array, query) == expected_index

def test_linear_search_with_negative_numbers():
    """Test linear_search with an array containing negative numbers."""
    array = [-5, 0, 5, -10]
    query = -10
    expected_index = 3
    assert linear_search(array, query) == expected_index

def test_linear_search_with_mixed_types():
    """Test linear_search with an array containing mixed types (integers and strings)."""
    array = [1, "a", 3.0, "b"]
    query = 3.0
    expected_index = 2
    assert linear_search(array, query) == expected_index

def test_linear_search_not_found_with_mixed_types():
    """Test linear_search when the query is not found in a mixed-type array."""
    array = [1, "a", 3.0, "b"]
    query = 99
    expected_index = -1
    assert linear_search(array, query) == expected_index