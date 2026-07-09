from typing import Any
import pytest
from source_module import double_sort

def test_double_sort_with_negative_numbers():
    """Tests double_sort with an array of negative integers."""
    input_list = [-1, -2, -3, -4, -5, -6, -7]
    expected_output = [-7, -6, -5, -4, -3, -2, -1]
    result = double_sort(input_list)
    assert result == expected_output

def test_double_sort_empty_list():
    """Tests double_sort with an empty list."""
    input_list = []
    expected_output = []
    result = double_sort(input_list)
    assert result == expected_output

def test_double_sort_with_shorter_list():
    """Tests double_sort with a list of length 6."""
    input_list = [-1, -2, -3, -4, -5, -6]
    expected_output = [-6, -5, -4, -3, -2, -1]
    result = double_sort(input_list)
    assert result == expected_output

def test_double_sort_with_mixed_numbers():
    """Tests double_sort with a list containing positive, negative, and zero values."""
    input_list = [-3, 10, 16, -42, 29]
    # Expected output is the fully sorted version
    expected_output = sorted(input_list)
    result = double_sort(input_list)
    assert result == expected_output

def test_double_sort_already_sorted():
    """Tests double_sort with an already sorted list."""
    input_list = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    result = double_sort(input_list)
    assert result == expected_output

def test_double_sort_reverse_sorted():
    """Tests double_sort with a reverse-sorted list."""
    input_list = [5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5]
    result = double_sort(input_list)
    assert result == expected_output

def test_double_sort_with_duplicates():
    """Tests double_sort with a list containing duplicate elements."""
    input_list = [5, 2, 8, 2, 5]
    expected_output = [2, 2, 5, 5, 8]
    result = double_sort(input_list)
    assert result == expected_output

def test_double_sort_single_element():
    """Tests double_sort with a list containing only one element."""
    input_list = [42]
    expected_output = [42]
    result = double_sort(input_list)
    assert result == expected_output