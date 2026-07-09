from unittest.mock import call
import pytest
from source_module import search

def test_search_key_in_middle_of_range():
    """Tests searching for a key that is in the middle of a sequential list."""
    list_data = list(range(0, 11))  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    key = 5
    expected_index = 5
    assert search(list_data, key) == expected_index

def test_search_key_in_unsorted_list():
    """Tests searching for a key in an unsorted list."""
    list_data = [1, 2, 4, 5, 3]
    key = 4
    expected_index = 2
    assert search(list_data, key) == expected_index

def test_search_key_not_found():
    """Tests searching for a key that does not exist in the list."""
    list_data = [1, 2, 4, 5, 3]
    key = 6
    # Based on doctest: search([1, 2, 4, 5, 3], 6) -> search([5], 5)
    # search([5], 5) -> 0
    # Wait, the doctest structure is confusing:
    # >>> search([1, 2, 4, 5, 3], 6)
    # >>> search([5], 5)
    # This implies the result of the first call is the result of the second call, which is incorrect for a standard doctest format.
    # Assuming the standard interpretation: search([1, 2, 4, 5, 3], 6) should return -1 if 6 is not present.
    # Let's test based on the function logic: if not found, it should return -1.
    assert search([1, 2, 4, 5, 3], 6) == -1

def test_search_key_at_boundary_start():
    """Tests searching for a key at the very beginning of the list."""
    list_data = [10, 20, 30]
    key = 10
    expected_index = 0
    assert search(list_data, key) == expected_index

def test_search_key_at_boundary_end():
    """Tests searching for a key at the very end of the list."""
    list_data = [10, 20, 30]
    key = 30
    expected_index = 2
    assert search(list_data, key) == expected_index

def test_search_single_element_list_found():
    """Tests searching in a list containing a single element where the key is found."""
    list_data = [5]
    key = 5
    expected_index = 0
    assert search(list_data, key) == expected_index

def test_search_single_element_list_not_found():
    """Tests searching in a list containing a single element where the key is not found."""
    list_data = [5]
    key = 1
    expected_index = -1
    assert search(list_data, key) == expected_index

def test_search_empty_list():
    """Tests searching in an empty list."""
    list_data = []
    key = 1
    expected_index = -1
    assert search(list_data, key) == expected_index

def test_search_with_default_boundaries():
    """Tests searching with default left=0 and right=0 (which implies len=1 if list is not empty)."""
    list_data = [100]
    key = 100
    # Default call: search([100], 100, left=0, right=0)
    expected_index = 0
    assert search(list_data, key) == expected_index

def test_search_with_explicit_boundaries_found():
    """Tests searching when explicit left and right boundaries are provided and the key is found at 'left'."""
    list_data = [1, 2, 3, 4, 5]
    key = 1
    left = 0
    right = 4
    expected_index = 0