from __future__ import annotations
import pytest
from source_module import double_linear_search


def test_double_linear_search_finds_first_element():
    """Test finding the first element when it's at the start of the array."""
    array = [1, 5, 5, 10]
    search_item = 1
    expected_index = 0
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_finds_middle_element_from_start():
    """Test finding an element that is found early in the search (start pointer)."""
    array = [1, 5, 5, 10]
    search_item = 5
    # Based on doctest: double_linear_search([1, 5, 5, 10], 5) -> 1
    expected_index = 1
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_finds_middle_element_from_end():
    """Test finding an element that is found late in the search (end pointer)."""
    array = [1, 5, 5, 10]
    search_item = 10
    # Based on doctest: double_linear_search([1, 5, 5, 10], 10) -> 3
    expected_index = 3
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_finds_duplicate_element_at_start():
    """Test finding a duplicate element at the start index."""
    array = [5, 5, 1, 10]
    search_item = 5
    expected_index = 0
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_finds_duplicate_element_at_end():
    """Test finding a duplicate element at the end index."""
    array = [1, 5, 1, 5]
    search_item = 5
    # The loop checks start_ind=0 (1) vs end_ind=3 (5). Returns 3.
    expected_index = 3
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
    """Test case with a single element array where the item is present."""
    array = [42]
    search_item = 42
    expected_index = 0
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_single_element_not_found():
    """Test case with a single element array where the item is not present."""
    array = [42]
    search_item = 100
    expected_index = -1
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_large_array_found_at_start():
    """Test a larger array where the item is found at the beginning."""
    array = [10, 20, 30, 40, 50]
    search_item = 10
    expected_index = 0
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_large_array_found_at_end():
    """Test a larger array where the item is found at the end."""
    array

# --- New tests from Iteration 2 ---
from unittest.mock import call
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import double_linear_search

def test_double_linear_search_doc_example_1():
    """
    Test case based on the first doctest example: searching for the first element.
    Expected: index 0 for value 1 in [1, 5, 5, 10].
    """
    array = [1, 5, 5, 10]
    search_item = 1
    expected_index = 0
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_doc_example_2():
    """
    Test case based on the second doctest example: searching for a middle element (5).
    The implementation should return the index of the first occurrence found during the double scan.
    For [1, 5, 5, 10], searching for 5:
    Start: array[0]=1, array[3]=10. Move in.
    Start: array[1]=5. Match found. Returns 1.
    """
    array = [1, 5, 5, 10]
    search_item = 5
    expected_index = 1
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_doc_example_3_search_not_found():
    """
    Test case based on the third doctest example: searching for a non-existent item (100).
    The doctest implies that if the item is not found, it should return the index of the item
    that *is* present if the search item matches another element, or return the index of the
    element that matches the search item if it exists.

    The doctest is:
    >>> double_linear_search([1, 5, 5, 100], 100)
    >>> double_linear_search([1, 5, 5, 10], 10)
    3

    This doctest structure is confusing as it seems to imply a nested call or a complex assertion.
    Based on the function signature and description ("return the index of search_item, if search_item is in array, else -1"),
    searching for 100 in [1, 5, 5, 10] should return -1.
    The second part of the doctest seems to be testing the result of the *second* call, not the first.
    We test the behavior for a clearly missing item.
    """
    array = [1, 5, 5, 10]
    search_item = 100
    expected_index = -1
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_item_not_present_at_boundaries():
    """
    Test case to ensure the search correctly handles items that are not present,
    especially when the array is searched from both ends until start_ind > end_ind.
    """
    array = [10, 20, 30, 40]
    search_item = 25
    expected_index = -1
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_item_not_present_in_middle():
    """
    Test case to ensure the search correctly handles items that are not present in the middle.
    """
    array = [1, 10, 100, 50]
    search_item = 5
    expected_index = -1
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_single_element_found_start():
    """
    Test case for an array with a single element, where the item is at the start.
    """
    array = [42]
    search_item = 42
    expected_index = 0
    assert double_linear_search(array, search_item) == expected_index

def test_double_linear_search_single_element_found_end():
    """
    Test case for an array with a single element, where the item is at the end.
    """
    array = [42]
    search_item = 42
    expected_index = 0