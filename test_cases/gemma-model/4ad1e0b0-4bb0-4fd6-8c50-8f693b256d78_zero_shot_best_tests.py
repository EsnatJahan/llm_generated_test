from collections.abc import Sequence
import math
from typing import Any, Protocol, TypeVar
import pytest
from source_module import jump_search

def test_jump_search_basic_case_integers():
    """Tests jump_search with a simple sorted list of integers where the item is present."""
    arr = [0, 1, 2, 3, 4, 5]
    item = 3
    expected_index = 3
    assert jump_search(arr, item) == expected_index

def test_jump_search_negative_integers():
    """Tests jump_search with a sorted list of negative integers."""
    arr = [-5, -2, -1]
    item = -1
    expected_index = 2
    assert jump_search(arr, item) == expected_index

def test_jump_search_item_not_found():
    """Tests jump_search when the item is not present in the array."""
    arr = [0, 1, 3, 4, 6, 8]
    item = 2
    assert jump_search(arr, item) == -1

def test_jump_search_item_smaller_than_min():
    """Tests jump_search when the item is smaller than the smallest element."""
    arr = [10, 20, 30]
    item = 5
    assert jump_search(arr, item) == -1

def test_jump_search_item_larger_than_max():
    """Tests jump_search when the item is larger than the largest element."""
    arr = [10, 20, 30]
    item = 40
    assert jump_search(arr, item) == -1

def test_jump_search_with_non_uniform_spacing():
    """Tests jump_search with elements that are not uniformly spaced."""
    arr = [0, 5, 10, 20]
    item = 8
    # Based on doctest inference: jump_search([0, 5, 10, 20], 8) should return -1
    assert jump_search(arr, item) == -1

def test_jump_search_large_list_found():
    """Tests jump_search on a long list where the item is found."""
    arr = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]
    item = 55
    expected_index = 10
    assert jump_search(arr, item) == expected_index

def test_jump_search_string_elements():
    """Tests jump_search with a list of strings."""
    arr = ["aa", "bb", "cc", "dd", "ee", "ff"]
    item = "ee"
    expected_index = 4
    assert jump_search(arr, item) == expected_index

def test_jump_search_empty_array():
    """Tests jump_search on an empty array."""
    arr = []
    item = 5
    assert jump_search(arr, item) == -1

def test_jump_search_single_element_found():
    """Tests jump_search when the array has only one element and it matches."""
    arr = [42]
    item = 42
    assert jump_search(arr, item) == 0

def test_jump_search_single_element_not_found():
    """Tests jump_search when the array has only one element and it does not match."""
    arr = [42]
    item = 10
    assert jump_search(arr, item) == -1

def test_jump_search_list_with_duplicates():
    """Tests jump_search on a list containing duplicate elements."""
    arr = [1, 1, 1, 3, 3, 5]
    item = 3
    # The implementation should find the first occurrence or any valid index.
    # Based on logic, it should find index 3 (the first 3) or index 4 (the second 3).
    # Let's trace: size=6, block_size=2.
    # 1. prev=0, step=2. arr[1]=1 < 3. prev=2, step=4. arr[3]=3. Loop terminates.
    #

# --- New tests from Iteration 2 ---
from collections.abc import Sequence
import math
from typing import Any, Protocol, TypeVar
import pytest
from unittest.mock import patch
from source_module import jump_search

def test_jump_search_doc_example_1():
    """
    Test case derived from doctest: jump_search([0, 1, 2, 3, 4, 5], 3) should return 3.
    This covers the standard case where the item is found within the initial block search.
    """
    arr = [0, 1, 2, 3, 4, 5]
    item = 3
    assert jump_search(arr, item) == 3

def test_jump_search_doc_example_2_negative():
    """
    Test case derived from doctest: jump_search([-5, -2, -1], -1) should return 2.
    This covers negative numbers and finding the last element.
    """
    arr = [-5, -2, -1]
    item = -1
    assert jump_search(arr, item) == 2

def test_jump_search_doc_example_3_large_list():
    """
    Test case derived from doctest: jump_search([0, 5, 10, 20], 8) should return 8 (index of 8 in the long list).
    This tests the jump search logic on a list where the block size calculation is non-trivial.
    The expected result 10 corresponds to the index of 8 in the provided long list.
    """
    arr = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]
    item = 55
    # Based on the docstring, the expected index is 10
    assert jump_search(arr, item) == 10

def test_jump_search_doc_example_4_strings():
    """
    Test case derived from doctest: jump_search(["aa", "bb", "cc", "dd", "ee", "ff"], "ee") should return 4.
    This tests the function's ability to handle sequence types (strings) correctly.
    """
    arr = ["aa", "bb", "cc", "dd", "ee", "ff"]
    item = "ee"
    assert jump_search(arr, item) == 4

def test_jump_search_item_smaller_than_min():
    """
    Test case to cover the case where the item is smaller than the first element.
    This should trigger the linear search phase immediately and return -1.
    """
    arr = [10, 20, 30]
    item = 5
    assert jump_search(arr, item) == -1

def test_jump_search_item_larger_than_max():
    """
    Test case to cover the case where the item is larger than the last element.
    This should trigger the block search to overshoot and return -1.
    """
    arr = [10, 20, 30]
    item = 40
    assert jump_search(arr, item) == -1

def test_jump_search_item_not_found_in_middle():
    """
    Test case to ensure the function correctly returns -1 when the item is not present,
    and the block search terminates correctly before the linear search fails.
    """
    arr = [0, 10, 20, 30, 40]
    item = 15
    assert jump_search(arr, item) == -1

def test_jump_search_empty_array():
    """
    Test case for the edge case of an empty input array.
    The code should handle arr_size = 0 gracefully.
    """
    arr = []
    item = 5
    assert jump_search(arr, item) == -1

def test_jump_search_single_element_found():
    """
    Test case for a single-element array where the item is found.
    """
    arr = [42]
    item = 42
    assert jump_search(arr, item) == 0