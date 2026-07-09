import pytest
from source_module import exchange_sort

def test_exchange_sort_reverse_sorted_list():
    """Tests exchange_sort with a list sorted in reverse order."""
    input_list = [5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5]
    assert exchange_sort(input_list) == expected_output

def test_exchange_sort_list_with_negative_numbers():
    """Tests exchange_sort with a list containing negative numbers."""
    input_list = [-1, -2, -3]
    expected_output = [-3, -2, -1]
    assert exchange_sort(input_list) == expected_output

def test_exchange_sort_already_sorted_list():
    """Tests exchange_sort with a list that is already sorted."""
    input_list = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    # Since the function modifies the list in place and returns it, we check the returned value.
    assert exchange_sort(input_list) == expected_output

def test_exchange_sort_list_with_mixed_numbers():
    """Tests exchange_sort with a list containing positive, negative, and zero."""
    input_list = [0, 10, -2, 5, 3]
    expected_output = [-2, 0, 3, 5, 10]
    assert exchange_sort(input_list) == expected_output

def test_exchange_sort_list_with_duplicates():
    """Tests exchange_sort with a list containing duplicate numbers."""
    input_list = [3, 1, 3, 1, 2]
    expected_output = [1, 1, 2, 3, 3]
    assert exchange_sort(input_list) == expected_output

def test_exchange_sort_empty_list():
    """Tests exchange_sort with an empty list (edge case)."""
    input_list = []
    expected_output = []
    assert exchange_sort(input_list) == expected_output

def test_exchange_sort_single_element_list():
    """Tests exchange_sort with a list containing only one element (edge case)."""
    input_list = [42]
    expected_output = [42]
    assert exchange_sort(input_list) == expected_output

def test_exchange_sort_list_with_all_same_elements():
    """Tests exchange_sort with a list where all elements are identical."""
    input_list = [7, 7, 7, 7]
    expected_output = [7, 7, 7, 7]
    assert exchange_sort(input_list) == expected_output