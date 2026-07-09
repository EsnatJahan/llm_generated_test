import pytest
from source_module import merge

def test_merge_reverse_sorted_array():
    """Test merge sort with a reverse-sorted array."""
    input_array = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert merge(input_array) == expected_output

def test_merge_already_sorted_array():
    """Test merge sort with an already sorted array."""
    input_array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    expected_output = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert merge(input_array) == expected_output

def test_merge_unsorted_array_mixed_values():
    """Test merge sort with an unsorted array containing mixed values."""
    input_array = [10, 22, 1, 2, 3, 9, 15, 23]
    expected_output = [1, 2, 3, 9, 10, 15, 22, 23]
    assert merge(input_array) == expected_output

def test_merge_single_element_array():
    """Test merge sort with an array containing only one element."""
    input_array = [100]
    expected_output = [100]
    assert merge(input_array) == expected_output

def test_merge_empty_array():
    """Test merge sort with an empty array."""
    input_array = []
    expected_output = []
    assert merge(input_array) == expected_output

def test_merge_array_with_duplicates():
    """Test merge sort with an array containing duplicate elements."""
    input_array = [3, 1, 3, 2]
    expected_output = [1, 2, 3, 3]
    assert merge(input_array) == expected_output

def test_merge_array_with_negative_numbers():
    """Test merge sort with an array containing negative numbers."""
    input_array = [-5, 10, -2, 0]
    expected_output = [-5, -2, 0, 10]
    assert merge(input_array) == expected_output

def test_merge_array_with_large_numbers():
    """Test merge sort with an array containing large numbers."""
    input_array = [1000, 1, 500, 2000]
    expected_output = [1, 500, 1000, 2000]
    assert merge(input_array) == expected_output