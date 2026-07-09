import pytest
from source_module import odd_even_sort

def test_odd_even_sort_example_1():
    """Tests the odd_even_sort with a mixed list requiring sorting."""
    input_list = [5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5]
    result = odd_even_sort(input_list)
    assert result == expected_output

def test_odd_even_sort_empty_list():
    """Tests the odd_even_sort with an empty list."""
    input_list = []
    expected_output = []
    result = odd_even_sort(input_list)
    assert result == expected_output

def test_odd_even_sort_with_negatives_and_positives():
    """Tests the odd_even_sort with a list containing negative numbers and positives."""
    input_list = [-10, -1, 10, 2]
    expected_output = [-10, -1, 2, 10]
    result = odd_even_sort(input_list)
    assert result == expected_output

def test_odd_even_sort_already_sorted():
    """Tests the odd_even_sort when the input list is already sorted."""
    input_list = [1, 2, 3, 4]
    expected_output = [1, 2, 3, 4]
    result = odd_even_sort(input_list)
    assert result == expected_output

def test_odd_even_sort_list_with_duplicates():
    """Tests the odd_even_sort with a list containing duplicate elements."""
    input_list = [3, 1, 3, 1]
    expected_output = [1, 1, 3, 3]
    result = odd_even_sort(input_list)
    assert result == expected_output

def test_odd_even_sort_list_with_all_same_elements():
    """Tests the odd_even_sort with a list where all elements are the same."""
    input_list = [5, 5, 5, 5]
    expected_output = [5, 5, 5, 5]
    result = odd_even_sort(input_list)
    assert result == expected_output

def test_odd_even_sort_list_with_negative_and_zero():
    """Tests the odd_even_sort with a list containing zero and negative numbers."""
    input_list = [0, -5, 2, -1]
    expected_output = [-5, -1, 0, 2]
    result = odd_even_sort(input_list)
    assert result == expected_output

def test_odd_even_sort_list_of_odd_length():
    """Tests the odd_even_sort with an input list of odd length."""
    input_list = [9, 8, 7, 6, 5, 4]
    expected_output = [4, 5, 6, 7, 8, 9]
    result = odd_even_sort(input_list)
    assert result == expected_output

def test_odd_even_sort_list_of_even_length():
    """Tests the odd_even_sort with an input list of even length."""
    input_list = [6, 5, 4, 3]
    expected_output = [3, 4, 5, 6]
    result = odd_even_sort(input_list)
    assert result == expected_output