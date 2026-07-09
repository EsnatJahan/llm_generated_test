import pytest
from source_module import get_histogram

def test_get_histogram_example_case_1():
    """Test get_histogram with the first example list provided in the docstring."""
    input_list = [3, 3, 2, 1]
    expected_output = {1: 1, 2: 1, 3: 2}
    assert get_histogram(input_list) == expected_output

def test_get_histogram_example_case_2():
    """Test get_histogram with the second example list provided in the docstring."""
    input_list = [2, 3, 5, 5, 5, 6, 4, 3, 7]
    expected_output = {2: 1, 3: 2, 4: 1, 5: 3, 6: 1, 7: 1}
    assert get_histogram(input_list) == expected_output

def test_get_histogram_empty_list():
    """Test get_histogram with an empty list, expecting an empty dictionary."""
    input_list = []
    expected_output = {}
    assert get_histogram(input_list) == expected_output

def test_get_histogram_single_element():
    """Test get_histogram with a list containing a single element."""
    input_list = [42]
    expected_output = {42: 1}
    assert get_histogram(input_list) == expected_output

def test_get_histogram_all_unique_elements():
    """Test get_histogram when all elements in the list are unique."""
    input_list = [10, 20, 30]
    expected_output = {10: 1, 20: 1, 30: 1}
    assert get_histogram(input_list) == expected_output

def test_get_histogram_with_negative_numbers():
    """Test get_histogram with a list containing negative numbers."""
    input_list = [-1, 0, -1, 5]
    expected_output = {-1: 2, 0: 1, 5: 1}
    assert get_histogram(input_list) == expected_output

def test_get_histogram_with_zeroes():
    """Test get_histogram with a list containing multiple zeroes."""
    input_list = [0, 0, 1, 0]
    expected_output = {0: 3, 1: 1}
    assert get_histogram(input_list) == expected_output

def test_get_histogram_mixed_types_if_allowed():
    """
    Test get_histogram with mixed types.
    Note: Since dictionary keys must be hashable, this test assumes input elements
    are hashable (e.g., int, str).
    """
    input_list = [1, "a", 1, "b", "a"]
    expected_output = {1: 2, "a": 2, "b": 1}
    assert get_histogram(input_list) == expected_output