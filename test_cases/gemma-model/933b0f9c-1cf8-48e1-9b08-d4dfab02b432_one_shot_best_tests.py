import pytest
from source_module import *
import random

def test_is_sorted_already_sorted():
    """Test is_sorted when the collection is already sorted in ascending order."""
    collection = [1, 2, 3, 4, 5]
    assert is_sorted(collection) is True

def test_is_sorted_reverse_sorted():
    """Test is_sorted when the collection is sorted in descending order."""
    collection = [5, 4, 3, 2, 1]
    assert is_sorted(collection) is False

def test_is_sorted_with_duplicates():
    """Test is_sorted when the collection contains duplicate elements and is sorted."""
    collection = [0, 2, 2, 3, 5]
    assert is_sorted(collection) is True

def test_is_sorted_unsorted():
    """Test is_sorted when the collection is unsorted."""
    collection = [3, 1, 2]
    assert is_sorted(collection) is False

def test_is_sorted_empty_list():
    """Test is_sorted on an empty list, which should be considered sorted."""
    collection = []
    assert is_sorted(collection) is True

def test_bogo_sort_example_case_1():
    """Test bogo_sort with the first example case provided in the docstring."""
    input_collection = [0, 5, 3, 2, 2]
    expected_output = [0, 2, 2, 3, 5]
    result = bogo_sort(input_collection)
    assert result == expected_output

def test_bogo_sort_empty_list():
    """Test bogo_sort with an empty list, which should return an empty list."""
    input_collection = []
    expected_output = []
    result = bogo_sort(input_collection)
    assert result == expected_output

def test_bogo_sort_negative_numbers():
    """Test bogo_sort with a collection of negative numbers."""
    input_collection = [-2, -5, -45]
    expected_output = [-45, -5, -2]
    result = bogo_sort(input_collection)
    assert result == expected_output

def test_bogo_sort_already_sorted():
    """Test bogo_sort when the input collection is already sorted."""
    input_collection = [1, 2, 3, 4]
    # Since bogo_sort shuffles until sorted, if it starts sorted, it should return it.
    result = bogo_sort(input_collection)
    assert result == input_collection

def test_bogo_sort_single_element():
    """Test bogo_sort with a collection containing only one element."""
    input_collection = [42]
    expected_output = [42]
    result = bogo_sort(input_collection)
    assert result == expected_output

def test_bogo_sort_with_duplicates_and_zeros():
    """Test bogo_sort with a collection containing zeros and duplicates."""
    input_collection = [5, 0, 5, 0]
    # Expected sorted order: [0, 0, 5, 5]
    result = bogo_sort(input_collection)
    assert result == [0, 0, 5, 5]

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import bogo_sort

def test_bogo_sort_doc_example_case_1():
    """Test bogo_sort with the first example from the docstring to ensure correctness."""
    # FIX: This test verifies the documented behavior for a standard unsorted list with duplicates.
    # Expected result derived from doctest: [0, 2, 2, 3, 5]
    result = bogo_sort([0, 5, 3, 2, 2])
    assert result == [0, 2, 2, 3, 5]

def test_bogo_sort_empty_list():
    """Test bogo_sort with an empty list, covering the base case."""
    # FIX: This test verifies the documented behavior for an empty input list.
    # Expected result derived from doctest: []
    result = bogo_sort([])
    assert result == []

def test_bogo_sort_negative_numbers():
    """Test bogo_sort with negative numbers, verifying correct sorting behavior."""
    # FIX: This test verifies the documented behavior for a list containing negative numbers.
    # Expected result derived from doctest: [-45, -5, -2]
    result = bogo_sort([-2, -5, -45])
    assert result == [-45, -5, -2]

def test_bogo_sort_already_sorted():
    """Test bogo_sort with an already sorted list. It should still return the list."""
    # FIX: This test covers the edge case where the input is already sorted.
    # The loop condition `while not is_sorted(collection)` should immediately fail if the list is sorted.
    input_list = [1, 2, 3, 4, 5]
    # Since bogo_sort shuffles the list, if it starts sorted, it might shuffle it, but the loop should terminate quickly.
    # The final result must be sorted.
    result = bogo_sort(input_list.copy())
    assert result == [1, 2, 3, 4, 5]

def test_bogo_sort_reverse_sorted():
    """Test bogo_sort with a reverse-sorted list to ensure it eventually sorts correctly."""
    # FIX: This test ensures the algorithm works correctly for a reverse-sorted input.
    input_list = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = bogo_sort(input_list.copy())
    assert result == expected

def test_bogo_sort_list_with_all_same_elements():
    """Test bogo_sort with a list containing only identical elements (edge case for duplicates)."""
    # FIX: This tests a boundary condition where all elements are the same. This should be considered sorted.
    input_list = [7, 7, 7, 7]
    result = bogo_sort(input_list.copy())
    assert result == [7, 7, 7, 7]

def test_bogo_sort_list_with_single_element():
    """Test bogo_sort with a list containing only one element (smallest non-empty list)."""
    # FIX: This tests the smallest possible non-empty input.
    input_list = [42]
    result = bogo_sort(input_list.copy())
    assert result == [42]

def test_bogo_sort_list_with_negative_and_positive():
    """Test bogo_sort with a mix of positive and negative numbers."""
    # FIX: This tests a mixed set of numbers to ensure comparison logic handles negatives correctly.
    input_list = [-10, 5, -1, 0]
    expected = [-10, -1, 0, 5]
    result = bogo_sort(input_list.copy())
    assert result == expected

def test_bogo_sort_large_random_list():
    """Test bogo_sort with a larger, randomly generated list to test performance/robustness over many iterations."""
    # FIX: This tests robustness with a larger input size (e.g., 10 elements) to ensure the shuffling and checking logic holds up.
    N = 10
    input_list = list(range(N))
    # Shuffle the input slightly before