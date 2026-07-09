from typing import Any
import pytest
from source_module import double_sort

def test_double_sort_with_negative_numbers():
    """Tests double_sort with an array of negative integers."""
    input_list = [-1, -2, -3, -4, -5, -6, -7]
    expected_output = [-7, -6, -5, -4, -3, -2, -1]
    # Since the function modifies the list in place and returns it, we check the return value.
    assert double_sort(input_list) == expected_output

def test_double_sort_empty_list():
    """Tests double_sort with an empty list."""
    input_list = []
    expected_output = []
    assert double_sort(input_list) == expected_output

def test_double_sort_with_shorter_list():
    """Tests double_sort with a list of length 6."""
    input_list = [-1, -2, -3, -4, -5, -6]
    expected_output = [-6, -5, -4, -3, -2, -1]
    assert double_sort(input_list) == expected_output

def test_double_sort_with_mixed_numbers():
    """Tests double_sort with a list containing positive, negative, and zero values."""
    input_list = [-3, 10, 16, -42, 29]
    # Expected result is the standard sorted version
    expected_output = sorted([-3, 10, 16, -42, 29])
    assert double_sort(input_list) == expected_output

def test_double_sort_already_sorted():
    """Tests double_sort with an already sorted list."""
    input_list = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert double_sort(input_list) == expected_output

def test_double_sort_with_duplicates():
    """Tests double_sort with a list containing duplicate elements."""
    input_list = [5, 2, 5, 1, 2]
    expected_output = [1, 2, 2, 5, 5]
    assert double_sort(input_list) == expected_output

def test_double_sort_single_element():
    """Tests double_sort with a list containing only one element."""
    input_list = [42]
    expected_output = [42]
    assert double_sort(input_list) == expected_output

def test_double_sort_with_zero():
    """Tests double_sort with a list containing zero."""
    input_list = [-5, 0, 5]
    expected_output = [-5, 0, 5]
    assert double_sort(input_list) == expected_output