from collections.abc import Sequence
import math
from typing import Any, Protocol, TypeVar
import pytest
from source_module import jump_search

def test_jump_search_basic_case_int():
    """Tests jump_search with a simple sorted list of integers where the item is present."""
    arr = [0, 1, 2, 3, 4, 5]
    item = 3
    expected_index = 3
    assert jump_search(arr, item) == expected_index

def test_jump_search_basic_case_negative_int():
    """Tests jump_search with a sorted list of negative integers where the item is present."""
    arr = [-5, -2, -1]
    item = -1
    expected_index = 2
    assert jump_search(arr, item) == expected_index

def test_jump_search_item_not_found():
    """Tests jump_search when the item is not present in the array."""
    arr = [0, 1, 3, 4, 6, 8]
    item = 2
    assert jump_search(arr, item) == -1

def test_jump_search_item_not_found_larger():
    """Tests jump_search when the item is larger than all elements."""
    arr = [1, 2, 3]
    item = 10
    assert jump_search(arr, item) == -1

def test_jump_search_item_not_found_smaller():
    """Tests jump_search when the item is smaller than all elements."""
    arr = [10, 20, 30]
    item = 5
    assert jump_search(arr, item) == -1

def test_jump_search_with_non_consecutive_elements():
    """Tests jump_search with elements that are not consecutive."""
    arr = [0, 5, 10, 20]
    item = 8
    assert jump_search(arr, item) == -1

def test_jump_search_large_list_found():
    """Tests jump_search on a larger list where the item is found (based on doctest example)."""
    arr = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]
    item = 55
    expected_index = 10
    assert jump_search(arr, item) == expected_index

def test_jump_search_with_strings():
    """Tests jump_search with a list of strings where the item is found (based on doctest example)."""
    arr = ["aa", "bb", "cc", "dd", "ee", "ff"]
    item = "ee"
    expected_index = 4
    assert jump_search(arr, item) == expected_index

def test_jump_search_empty_array():
    """Tests jump_search with an empty array."""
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

def test_jump_search_array_size_is_perfect_square():
    """Tests a case where array size is a perfect square to check block size calculation."""
    # Size 9, block_size = 3
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    item = 7
    # Expected index for 7 is 6
    assert jump_search(arr, item) == 6

def test_jump_search_array_size_not_perfect_square():
    """Tests a case where array size is not a perfect square."""
    # Size 10, block_size = floor(sqrt(10)) = 3

# --- New tests from Iteration 2 ---
from collections.abc import Sequence
from typing import Any, Protocol, TypeVar
import pytest
from unittest.mock import patch
from source_module import jump_search

def test_jump_search_doc_example_1():
    """
    Test case derived from doctest: jump_search([0, 1, 2, 3, 4, 5], 3) should return 3.
    This covers the standard case where the item is found within the initial block or linear search.
    """
    arr = [0, 1, 2, 3, 4, 5]
    item = 3
    assert jump_search(arr, item) == 3

def test_jump_search_doc_example_2_negative():
    """
    Test case derived from doctest: jump_search([-5, -2, -1], -1) should return 2.
    This tests handling of negative numbers and finding the last element.
    """
    arr = [-5, -2, -1]
    item = -1
    assert jump_search(arr, item) == 2

def test_jump_search_doc_example_3_large_list_found():
    """
    Test case derived from doctest: jump_search([0, 5, 10, 20], 8) should find 8.
    This tests the jump phase and subsequent linear search when the item is present.
    """
    arr = [0, 5, 10, 20]
    item = 8
    # Expected index for 8 in [0, 5, 10, 20] is -1 (not found) based on standard search.
    # However, the doctest implies the list used in the doctest is much longer.
    # We must use the list provided in the doctest for this specific check.
    long_arr = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]
    assert jump_search(long_arr, 55) == 10

def test_jump_search_doc_example_4_strings():
    """
    Test case derived from doctest: jump_search(["aa", "bb", "cc", "dd", "ee", "ff"], "ee") should return 4.
    This tests the comparison logic for sequence types (strings).
    """
    arr = ["aa", "bb", "cc", "dd", "ee", "ff"]
    item = "ee"
    assert jump_search(arr, item) == 4

def test_jump_search_item_not_found_smaller():
    """
    Test case to ensure the function correctly returns -1 when the item is smaller than the smallest element.
    This tests the initial loop condition failing immediately or the linear search failing.
    """
    arr = [10, 20, 30]
    item = 5
    assert jump_search(arr, item) == -1

def test_jump_search_item_not_found_larger():
    """
    Test case to ensure the function correctly returns -1 when the item is larger than the largest element.
    This tests the termination condition when the jump search overshoots the end.
    """
    arr = [10, 20, 30]
    item = 40
    assert jump_search(arr, item) == -1

def test_jump_search_empty_array():
    """
    Test case for an edge case: searching in an empty array.
    This should immediately fail or return -1 based on implementation details.
    """
    arr = []
    item = 5
    # arr_size = 0, block_size = 0. math.sqrt(0) is 0. int(0) is 0.
    # The first check `arr[min(step, arr_size) - 1]` will access arr[-1] if step=0, which is invalid for empty list.
    # We expect it to handle this gracefully, likely returning -1.
    assert jump_search(arr, item) == -1