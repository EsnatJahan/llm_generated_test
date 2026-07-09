import pytest
from source_module import merge

def test_merge_already_sorted_array():
    """Test merge with an already sorted array."""
    input_array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    expected_output = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert merge(input_array) == expected_output

def test_merge_reverse_sorted_array():
    """Test merge with a reverse sorted array."""
    input_array = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert merge(input_array) == expected_output

def test_merge_unsorted_array_complex():
    """Test merge with a complex unsorted array."""
    input_array = [10, 22, 1, 2, 3, 9, 15, 23]
    expected_output = [1, 2, 3, 9, 10, 15, 22, 23]
    assert merge(input_array) == expected_output

def test_merge_single_element_array():
    """Test merge with a single element array."""
    input_array = [100]
    expected_output = [100]
    assert merge(input_array) == expected_output

def test_merge_empty_array():
    """Test merge with an empty array."""
    input_array = []
    expected_output = []
    assert merge(input_array) == expected_output

def test_merge_odd_length_array():
    """Test merge with an array of odd length."""
    # Test case: [3, 1, 2] -> merge([3]) -> [3], merge([1, 2]) -> [1, 2]. Merge([3], [1, 2]) -> [1, 2, 3]
    input_array = [3, 1, 2]
    expected_output = [1, 2, 3]
    assert merge(input_array) == expected_output

def test_merge_even_length_array():
    """Test merge with an array of even length."""
    # Test case: [5, 4, 3, 2, 1, 6]
    input_array = [5, 4, 3, 2, 1, 6]
    expected_output = [1, 2, 3, 4, 5, 6]
    assert merge(input_array) == expected_output

def test_merge_array_with_duplicates():
    """Test merge with an array containing duplicate elements."""
    input_array = [5, 2, 5, 1, 2]
    expected_output = [1, 2, 2, 5, 5]
    assert merge(input_array) == expected_output

def test_merge_array_with_negative_numbers():
    """Test merge with an array containing negative numbers."""
    input_array = [-5, 10, -1, 0]
    expected_output = [-5, -1, 0, 10]
    assert merge(input_array) == expected_output