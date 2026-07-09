from __future__ import annotations
from random import randrange
import pytest
from source_module import quick_sort

def test_quick_sort_example_case():
    """Tests quick_sort with a standard list containing duplicates."""
    input_list = [0, 5, 3, 2, 2]
    expected_output = [0, 2, 2, 3, 5]
    assert quick_sort(input_list) == expected_output

def test_quick_sort_empty_list():
    """Tests quick_sort with an empty list."""
    input_list = []
    expected_output = []
    assert quick_sort(input_list) == expected_output

def test_quick_sort_list_with_negatives_and_zero():
    """Tests quick_sort with a list containing negative numbers and zero."""
    input_list = [-2, 5, 0, -45]
    expected_output = [-45, -2, 0, 5]
    assert quick_sort(input_list) == expected_output

def test_quick_sort_already_sorted_list():
    """Tests quick_sort with an already sorted list."""
    input_list = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert quick_sort(input_list) == expected_output

def test_quick_sort_reverse_sorted_list():
    """Tests quick_sort with a reverse-sorted list."""
    input_list = [5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5]
    assert quick_sort(input_list) == expected_output

def test_quick_sort_list_with_all_same_elements():
    """Tests quick_sort with a list where all elements are identical."""
    input_list = [7, 7, 7, 7]
    expected_output = [7, 7, 7, 7]
    assert quick_sort(input_list) == expected_output

def test_quick_sort_single_element_list():
    """Tests quick_sort with a list containing only one element (base case)."""
    input_list = [42]
    expected_output = [42]
    assert quick_sort(input_list) == expected_output

def test_quick_sort_list_with_negative_and_positive_mix():
    """Tests quick_sort with a mixed list of positive and negative integers."""
    input_list = [-10, 1, -5, 3]
    expected_output = [-10, -5, 1, 3]
    assert quick_sort(input_list) == expected_output