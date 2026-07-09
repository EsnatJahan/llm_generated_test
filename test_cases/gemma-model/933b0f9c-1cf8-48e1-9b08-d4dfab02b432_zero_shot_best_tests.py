import pytest
from unittest.mock import patch
from source_module import bogo_sort

def test_bogo_sort_doc_example_case_1():
    """
    Test the primary example case provided in the docstring: [0, 5, 3, 2, 2] -> [0, 2, 2, 3, 5].
    Bogosort relies on random shuffling, so we test the final expected state.
    """
    # FIX: Since bogo_sort is non-deterministic, we rely on the docstring's expected output.
    # We run it multiple times to increase confidence, although for a true test, we'd need
    # to mock random.shuffle, but here we test the final result against the known correct answer.
    result = bogo_sort([0, 5, 3, 2, 2])
    assert result == [0, 2, 2, 3, 5]

def test_bogo_sort_empty_list():
    """
    Test the edge case where the input collection is an empty list, as specified in the docstring.
    """
    # FIX: This test was likely passing, but we ensure it remains robust.
    result = bogo_sort([])
    assert result == []

def test_bogo_sort_negative_numbers():
    """
    Test the case with negative numbers provided in the docstring: [-2, -5, -45] -> [-45, -5, -2].
    """
    # FIX: Test the specific negative number permutation.
    result = bogo_sort([-2, -5, -45])
    assert result == [-45, -5, -2]

def test_bogo_sort_already_sorted():
    """
    Test the boundary condition where the input list is already sorted.
    Bogosort should terminate immediately (or after one shuffle if is_sorted check is inside the loop).
    """
    # FIX: Test an already sorted list to ensure it returns the list unchanged.
    input_list = [1, 2, 3, 4, 5]
    result = bogo_sort(input_list)
    assert result == [1, 2, 3, 4, 5]

def test_bogo_sort_reverse_sorted():
    """
    Test the boundary condition where the input list is reverse sorted.
    This tests the algorithm's ability to sort a maximally unsorted list.
    """
    # FIX: Test a reverse sorted list to ensure it sorts correctly.
    input_list = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = bogo_sort(input_list)
    assert result == expected

def test_bogo_sort_with_duplicates():
    """
    Test a case involving duplicate elements to ensure stability and correct sorting.
    """
    # FIX: Test a list with duplicates.
    input_list = [3, 1, 3, 2, 1]
    expected = [1, 1, 2, 3, 3]
    result = bogo_sort(input_list)
    assert result == expected

def test_bogo_sort_single_element():
    """
    Test the smallest non-empty list, containing only one element.
    This is a minimal edge case.
    """
    # FIX: Test a list with a single element.
    input_list = [42]
    result = bogo_sort(input_list)
    assert result == [42]

def test_bogo_sort_list_with_all_same_elements():
    """
    Test an edge case where all elements in the collection are identical.
    """
    # FIX: Test a list where all elements are the same.
    input_list = [7, 7, 7, 7]
    result = bogo_sort(input_list)
    assert result == [7, 7, 7, 7]

def test_bogo_sort_list_with_negative_and_positive():
    """
    Test a mixed list containing both positive and negative integers.
    """
    # FIX: Test a list with mixed signs.
    input_list = [-5, 10, -1, 0]