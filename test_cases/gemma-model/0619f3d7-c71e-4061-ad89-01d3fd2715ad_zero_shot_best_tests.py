import pytest
from source_module import selection_sort

def test_selection_sort_example_case_with_duplicates():
    """Tests selection_sort with a list containing duplicates."""
    input_list = [0, 5, 3, 2, 2]
    expected_output = [0, 2, 2, 3, 5]
    assert selection_sort(input_list) == expected_output

def test_selection_sort_empty_list():
    """Tests selection_sort with an empty list."""
    input_list = []
    expected_output = []
    assert selection_sort(input_list) == expected_output

def test_selection_sort_list_with_negative_numbers():
    """Tests selection_sort with a list containing negative integers."""
    input_list = [-2, -5, -45]
    expected_output = [-45, -5, -2]
    assert selection_sort(input_list) == expected_output

def test_selection_sort_already_sorted_list():
    """Tests selection_sort with a list that is already sorted."""
    input_list = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert selection_sort(input_list) == expected_output

def test_selection_sort_reverse_sorted_list():
    """Tests selection_sort with a list sorted in reverse order."""
    input_list = [5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5]
    assert selection_sort(input_list) == expected_output

def test_selection_sort_list_with_all_same_elements():
    """Tests selection_sort with a list where all elements are identical."""
    input_list = [7, 7, 7, 7]
    expected_output = [7, 7, 7, 7]
    assert selection_sort(input_list) == expected_output

def test_selection_sort_list_with_single_element():
    """Tests selection_sort with a list containing only one element."""
    input_list = [42]
    expected_output = [42]
    assert selection_sort(input_list) == expected_output

def test_selection_sort_list_with_mixed_positive_and_negative():
    """Tests selection_sort with a list containing mixed positive and negative numbers."""
    input_list = [5, -1, 0, -3, 2]
    expected_output = [-3, -1, 0, 2, 5]
    assert selection_sort(input_list) == expected_output