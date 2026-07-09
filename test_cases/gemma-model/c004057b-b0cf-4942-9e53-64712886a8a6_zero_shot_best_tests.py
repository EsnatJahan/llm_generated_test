from __future__ import annotations
import pytest
from source_module import double_linear_search

def test_double_linear_search_finds_first_occurrence_from_start():
    """Test finding an item at the beginning of the array."""
    array = [1, 5, 5, 10]
    search_item = 1
    expected_index = 0
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_finds_first_occurrence_from_end():
    """Test finding an item at the end of the array."""
    array = [1, 5, 5, 10]
    search_item = 10
    expected_index = 3
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_finds_middle_occurrence_from_start():
    """Test finding an item in the middle from the start side."""
    array = [1, 5, 5, 10]
    search_item = 5
    # Based on the logic (checking start_ind first), it should return the first 5 at index 1
    expected_index = 1
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_finds_middle_occurrence_from_end():
    """Test finding an item in the middle from the end side."""
    array = [1, 5, 5, 10]
    search_item = 5
    # The logic checks start_ind first. If array[0] != 5, it checks array[3] (10 != 5).
    # Then start_ind=1, end_ind=2. array[1] == 5, so it should return 1.
    expected_index = 1
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_item_not_present():
    """Test case where the search item is not present in the array."""
    array = [1, 2, 3, 4]
    search_item = 99
    expected_index = -1
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_empty_array():
    """Test behavior with an empty input array."""
    array = []
    search_item = 5
    expected_index = -1
    # len(array) - 1 will be -1. start_ind (0) <= end_ind (-1) is False immediately.
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_single_element_found():
    """Test case with a single element array where the item is found."""
    array = [42]
    search_item = 42
    expected_index = 0
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_single_element_not_found():
    """Test case with a single element array where the item is not found."""
    array = [42]
    search_item = 100
    expected_index = -1
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_all_elements_same():
    """Test case where all elements are the same and the item is present."""
    array = [7, 7, 7, 7]
    search_item = 7
    # Should return the first index checked, which is 0
    expected_index = 0
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_all_elements_same_not_found():
    """Test case where all elements are the same but the item is not present."""
    array = [7, 7, 7, 7]
    search_item = 8
    expected_index = -1
    assert double_linear_search(array, search_item) == expected_index