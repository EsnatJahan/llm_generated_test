import pytest
from source_module import linear_search


def test_linear_search_element_found_at_start():
    """Test linear_search when the query is the first element of the array."""
    array = [10, 20, 30, 40]
    query = 10
    assert linear_search(array, query) == 0

def test_linear_search_element_found_in_middle():
    """Test linear_search when the query is in the middle of the array."""
    array = [10, 20, 30, 40]
    query = 30
    assert linear_search(array, query) == 2

def test_linear_search_element_found_at_end():
    """Test linear_search when the query is the last element of the array."""
    array = [10, 20, 30, 40]
    query = 40
    assert linear_search(array, query) == 3

def test_linear_search_element_not_found():
    """Test linear_search when the query element is not present in the array."""
    array = [1, 2, 3, 4]
    query = 99
    assert linear_search(array, query) == -1

def test_linear_search_empty_array():
    """Test linear_search with an empty input array."""
    array = []
    query = 5
    assert linear_search(array, query) == -1

def test_linear_search_array_with_duplicates():
    """Test linear_search when the array contains duplicate elements, ensuring the first occurrence is returned."""
    array = [5, 10, 5, 15]
    query = 5
    # Should return the index of the first occurrence
    assert linear_search(array, query) == 0

def test_linear_search_with_negative_numbers():
    """Test linear_search with an array containing negative numbers."""
    array = [-5, 0, 5, -10]
    query = -10
    assert linear_search(array, query) == 3

def test_linear_search_with_floats():
    """Test linear_search with an array containing floating-point numbers."""
    array = [1.5, 2.5, 3.5]
    query = 2.5
    assert linear_search(array, query) == 1

def test_linear_search_all_elements_match():
    """Test linear_search when all elements in the array match the query."""
    array = [7, 7, 7]
    query = 7
    # Should return the index of the first match
    assert linear_search(array, query) == 0