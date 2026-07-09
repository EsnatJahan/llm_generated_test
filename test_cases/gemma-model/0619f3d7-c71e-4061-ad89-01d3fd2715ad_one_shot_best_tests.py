import pytest
from source_module import selection_sort

def test_selection_sort_example_case():
    """Tests the selection_sort function with a standard unsorted list."""
    input_list = [0, 5, 3, 2, 2]
    expected_output = [0, 2, 2, 3, 5]
    assert selection_sort(input_list) == expected_output

def test_selection_sort_empty_list():
    """Tests the selection_sort function with an empty list."""
    input_list = []
    expected_output = []
    assert selection_sort(input_list) == expected_output

def test_selection_sort_list_with_negatives():
    """Tests the selection_sort function with a list containing negative integers."""
    input_list = [-2, -5, -45]
    expected_output = [-45, -5, -2]
    assert selection_sort(input_list) == expected_output

def test_selection_sort_already_sorted_list():
    """Tests the selection_sort function with an already sorted list."""
    input_list = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert selection_sort(input_list) == expected_output

def test_selection_sort_list_with_duplicates():
    """Tests the selection_sort function with a list containing duplicate elements."""
    input_list = [4, 1, 4, 2, 1]
    expected_output = [1, 1, 2, 4, 4]
    assert selection_sort(input_list) == expected_output

def test_selection_sort_single_element_list():
    """Tests the selection_sort function with a list containing only one element."""
    input_list = [42]
    expected_output = [42]
    assert selection_sort(input_list) == expected_output

def test_selection_sort_list_with_all_same_elements():
    """Tests the selection_sort function with a list where all elements are identical."""
    input_list = [7, 7, 7, 7]
    expected_output = [7, 7, 7, 7]
    assert selection_sort(input_list) == expected_output

def test_selection_sort_list_with_mixed_positive_and_negative():
    """Tests the selection_sort function with a list containing mixed positive and negative numbers."""
    input_list = [5, -1, 0, 3, -5]
    expected_output = [-5, -1, 0, 3, 5]
    assert selection_sort(input_list) == expected_output