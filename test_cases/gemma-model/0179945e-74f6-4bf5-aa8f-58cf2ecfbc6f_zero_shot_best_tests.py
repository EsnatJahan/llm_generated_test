from typing import Any
import pytest
from source_module import mode

def test_mode_empty_list():
    """Test case for an empty input list, which should return an empty list."""
    assert mode([]) == []

def test_mode_single_element():
    """Test case for a list with a single element."""
    assert mode([5]) == [5]

def test_mode_all_elements_same():
    """Test case where all elements are the same."""
    assert mode([7, 7, 7, 7]) == [7]

def test_mode_simple_case_first_mode():
    """Test case matching the first doctest example."""
    input_list = [2, 3, 4, 5, 3, 4, 2, 5, 2, 2, 4, 2, 2, 2]
    expected = [2]
    assert mode(input_list) == expected

def test_mode_simple_case_second_mode():
    """Test case matching the second doctest example."""
    input_list = [3, 4, 5, 3, 4, 2, 5, 2, 2, 4, 4, 2, 2, 2]
    expected = [2]
    assert mode(input_list) == expected

def test_mode_multiple_modes_case():
    """Test case matching the third doctest example where two modes exist."""
    input_list = [3, 4, 5, 3, 4, 2, 5, 2, 2, 4, 4, 4, 2, 2, 4, 2]
    # The expected result is sorted, so [2, 4] is correct.
    expected = [2, 4]
    assert mode(input_list) == expected

def test_mode_string_data_case_first_mode():
    """Test case matching the fourth doctest example with strings."""
    input_list = ["x", "y", "y", "z"]
    expected = ['y']
    assert mode(input_list) == expected

def test_mode_string_data_case_multiple_modes():
    """Test case matching the fifth doctest example with strings."""
    input_list = ["x", "x", "y", "y", "z"]
    # The result should be sorted: ['x', 'y']
    expected = ['x', 'y']
    assert mode(input_list) == expected

def test_mode_negative_numbers():
    """Test case with negative integers."""
    input_list = [-1, -2, -1, 0, 0]
    # Counts: -1: 2, -2: 1, 0: 2. Max count is 2. Modes are -1 and 0.
    # Result should be sorted: [-1, 0]
    expected = [-1, 0]
    assert mode(input_list) == expected

def test_mode_mixed_types():
    """Test case with mixed numeric types."""
    input_list = [1, 2, 1, 3, 2]
    # Counts: 1: 2, 2: 2, 3: 1. Max count is 2. Modes are 1 and 2.
    # Result should be sorted: [1, 2]
    expected = [1, 2]
    assert mode(input_list) == expected

def test_mode_all_unique_elements():
    """Test case where all elements are unique (each element is a mode)."""
    input_list = [10, 20, 30, 40]
    # All counts are 1. Max count is 1. Modes are 10, 20, 30, 40.
    # Result should be sorted: [10, 20, 30, 40]
    expected = [10, 20, 30, 40]
    assert mode(input_list) == expected

def test_mode_list_with_duplicates_and_zeros():
    """Test case involving zeros and duplicates."""
    input_list = [0, 0, 1, 2, 2, 3]
    # Counts: 0: 2, 1: 1, 2: 2, 3