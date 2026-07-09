from unittest.mock import call
import pytest
from source_module import search

def test_search_finds_middle_element():
    """Tests finding an element in a sequence where the element is in the middle."""
    list_data = list(range(0, 11))  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    key = 5
    expected_index = 5
    assert search(list_data, key) == expected_index

def test_search_finds_element_in_unsorted_list():
    """Tests finding an element in a small unsorted list."""
    list_data = [1, 2, 4, 5, 3]
    key = 4
    expected_index = 2
    assert search(list_data, key) == expected_index

def test_search_key_not_found_in_list():
    """Tests searching for a key that does not exist in the list."""
    list_data = [1, 2, 3, 4]
    key = 99
    # Based on the logic, if not found, it should return -1
    assert search(list_data, key) == -1

def test_search_key_not_found_in_empty_list():
    """Tests searching for a key in an empty list (edge case)."""
    list_data = []
    key = 1
    # Based on doctest: search([], 1) -> "" (which implies -1 for failure)
    assert search(list_data, key) == -1

def test_search_finds_first_element():
    """Tests finding the key at the leftmost boundary (left pointer)."""
    list_data = [10, 20, 30]
    key = 10
    # The initial call starts with left=0, right=2.
    assert search(list_data, key) == 0

def test_search_finds_last_element():
    """Tests finding the key at the rightmost boundary (right pointer)."""
    list_data = [10, 20, 30]
    key = 30
    # The initial call starts with left=0, right=2.
    assert search(list_data, key) == 2

def test_search_finds_element_in_single_element_list():
    """Tests searching in a list containing only one element."""
    list_data = [5]
    key = 5
    expected_index = 0
    assert search(list_data, key) == expected_index

def test_search_key_not_found_in_single_element_list():
    """Tests searching for a key that does not exist in a single-element list."""
    list_data = [5]
    key = 1
    assert search(list_data, key) == -1

def test_search_handles_recursion_with_subsequent_calls():
    """Tests a case that requires recursive calls to narrow down the search space."""
    list_data = [1, 2, 3, 4, 5]
    key = 3
    expected_index = 2
    assert search(list_data, key) == expected_index

def test_search_with_default_initial_parameters():
    """Tests the behavior when default left=0 and right=0 are used initially,
    forcing right to be calculated as len-1."""
    list_data = [10, 20, 30, 40] # len=4, right should be 3
    key = 40
    # Initial call: left=0, right=0. right is updated to 3.
    assert search(list_data, key) == 3

def test_search_with_negative_indices_if_allowed_by_logic():
    """Tests behavior when the search space is small and the key is not found."""
    list_data = [1, 2]
    key = 3
    # Initial call: left=0, right=0. right becomes 1.
    # search([1, 2], 3, 0, 1) -> list[0]!=3, list[1]!=3 -> search(..., 1, 0)
    # search(..., 1, 0) -> left > right (1 >