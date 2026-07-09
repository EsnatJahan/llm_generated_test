import pytest
from source_module import *

def test_merge_sort_normal_case():
    """Tests merge_sort with a standard list of unsorted integers."""
    collection = [0, 5, 3, 2, 2]
    expected = [0, 2, 2, 3, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_empty_list():
    """Tests merge_sort with an empty list."""
    collection = []
    expected = []
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_duplicates():
    """Tests merge_sort with a list containing duplicate elements."""
    collection = [4, 1, 4, 2, 1]
    expected = [1, 1, 2, 4, 4]
    assert merge_sort(collection) == expected

def test_merge_sort_already_sorted_list():
    """Tests merge_sort with a list that is already sorted."""
    collection = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_reverse_sorted_list():
    """Tests merge_sort with a list sorted in reverse order."""
    collection = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_negative_numbers():
    """Tests merge_sort with a list containing negative numbers."""
    collection = [-2, -5, -45]
    expected = [-45, -5, -2]
    assert merge_sort(collection) == expected

def test_merge_sort_single_element_list():
    """Tests merge_sort with a list containing only one element."""
    collection = [42]
    expected = [42]
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_mixed_types_if_comparable():
    """Tests merge_sort with a list of comparable items (e.g., strings)."""
    collection = ["banana", "apple", "cherry", "date"]
    expected = ["apple", "banana", "cherry", "date"]
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_all_same_elements():
    """Tests merge_sort with a list where all elements are identical."""
    collection = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    assert merge_sort(collection) == expected

def test_merge_sort_large_list():
    """Tests merge_sort with a moderately larger list."""
    collection = [9, 1, 8, 2, 7, 3, 6, 4, 5]
    expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_empty_sublists_in_recursion():
    """Tests a case that might stress the base case handling during recursion."""
    # This tests the recursive calls leading to empty lists being merged
    collection = [1, 2, 3, 4]
    expected = [1, 2, 3, 4]
    assert merge_sort(collection) == expected

def test_merge_function_basic_merge():
    """Tests the internal merge function with two simple sorted lists."""
    left = [1, 3, 5]
    right = [2, 4, 6]
    expected = [1, 2, 3, 4, 5, 6]
    assert merge(left, right) == expected

def test_merge_function_left_is_shorter():
    """Tests the internal merge function when the left list is shorter."""
    left = [1, 5]
    right = [2, 3, 4, 6]
    expected = [1, 2, 3, 4, 5, 6]
    assert merge(left, right) == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import merge_sort

def test_merge_sort_doctest_case_1():
    """
    Test case derived directly from the doctest example: merge_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5].
    This ensures the core logic handles a mixed list correctly.
    """
    collection = [0, 5, 3, 2, 2]
    expected = [0, 2, 2, 3, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_doctest_case_2_empty_list():
    """
    Test case derived directly from the doctest example: merge_sort([]) == [].
    This tests the base case for an empty input list.
    """
    collection = []
    expected = []
    assert merge_sort(collection) == expected

def test_merge_sort_doctest_case_3_negative_numbers():
    """
    Test case derived directly from the doctest example: merge_sort([-2, -5, -45]) == [-45, -5, -2].
    This ensures correct sorting behavior with negative integers.
    """
    collection = [-2, -5, -45]
    expected = [-45, -5, -2]
    assert merge_sort(collection) == expected

def test_merge_sort_single_element():
    """
    Test case for the boundary condition where the input list contains only one element.
    This tests the base case: len(collection) <= 1.
    """
    collection = [42]
    expected = [42]
    assert merge_sort(collection) == expected

def test_merge_sort_already_sorted():
    """
    Test case for an already sorted list to ensure efficiency and correctness when no swaps are needed.
    This covers a common non-trivial input scenario.
    """
    collection = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_reverse_sorted():
    """
    Test case for a reverse-sorted list to ensure the merge operation handles maximum merging complexity.
    This tests the worst-case scenario for comparison sorting logic.
    """
    collection = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_duplicates_complex():
    """
    Test case for a list containing many duplicate elements to stress the merge logic's handling of equality.
    This checks if duplicates are preserved in the correct sorted order.
    """
    collection = [5, 1, 5, 2, 1, 2]
    expected = [1, 1, 2, 2, 5, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_all_same_elements():
    """
    Edge case: Test a list where all elements are identical.
    This ensures the merge function correctly handles when left and right lists contain equal elements.
    """
    collection = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_zero():
    """
    Edge case: Test a list containing zero, ensuring it sorts correctly relative to positive numbers.
    """
    collection = [5, 0, 3]
    expected = [0, 3, 5]
    assert merge_sort(collection) == expected

def test_merge_sort_list_with_large_numbers():
    """
    Edge case: Test with larger integer values to ensure standard integer comparison works correctly.
    """
    collection = [1000, 1, 500, 2]
    expected = [1, 2, 500, 1000]
    assert merge_sort(collection) == expected