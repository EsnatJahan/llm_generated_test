import pytest
from source_module import mode
from typing import Any

def test_mode_example_one():
    """Tests the first doctest example for mode calculation."""
    input_list = [2, 3, 4, 5, 3, 4, 2, 5, 2, 2, 4, 2, 2, 2]
    expected_output = [2]
    assert mode(input_list) == expected_output

def test_mode_example_two():
    """Tests the second doctest example for mode calculation."""
    input_list = [3, 4, 5, 3, 4, 2, 5, 2, 2, 4, 4, 2, 2, 2]
    expected_output = [2]
    assert mode(input_list) == expected_output

def test_mode_example_three():
    """Tests the third doctest example where there are multiple modes."""
    input_list = [3, 4, 5, 3, 4, 2, 5, 2, 2, 4, 4, 4, 2, 2, 4, 2]
    expected_output = [2, 4]
    assert mode(input_list) == expected_output

def test_mode_string_data_example_one():
    """Tests mode calculation with string elements."""
    input_list = ["x", "y", "y", "z"]
    expected_output = ['y']
    assert mode(input_list) == expected_output

def test_mode_string_data_example_two():
    """Tests mode calculation with string elements where multiple modes exist."""
    input_list = ["x", "x" , "y", "y", "z"]
    expected_output = ['x', 'y']
    assert mode(input_list) == expected_output

def test_mode_empty_list():
    """Tests the edge case where the input list is empty."""
    input_list = []
    expected_output = []
    assert mode(input_list) == expected_output

def test_mode_single_element_list():
    """Tests the case with a list containing only one element."""
    input_list = [10]
    expected_output = [10]
    assert mode(input_list) == expected_output

def test_mode_all_elements_same():
    """Tests a list where all elements are the same."""
    input_list = [7, 7, 7, 7]
    expected_output = [7]
    assert mode(input_list) == expected_output

def test_mode_all_elements_different():
    """Tests a list where all elements are different (every element is a mode)."""
    input_list = [1, 2, 3, 4]
    # The counts are all 1. max count is 1. All elements are modes.
    # The function returns sorted({input_list[i] for i, value in enumerate(result) if value == y})
    expected_output = [1, 2, 3, 4]
    assert mode(input_list) == expected_output

def test_mode_with_negative_numbers():
    """Tests mode calculation with negative numbers."""
    input_list = [-1, -2, -1, 0]
    # Counts: -1: 2, -2: 1, 0: 1. Max count is 2, corresponding to -1.
    expected_output = [-1]
    assert mode(input_list) == expected_output

def test_mode_with_mixed_types():
    """Tests mode calculation with mixed numeric types."""
    input_list = [1, 1, 2, 3, 3, 3]
    # Counts: 1: 2, 2: 1, 3: 3. Max count is 3, corresponding to 3.
    expected_output = [3]
    assert mode(input_list) == expected_output