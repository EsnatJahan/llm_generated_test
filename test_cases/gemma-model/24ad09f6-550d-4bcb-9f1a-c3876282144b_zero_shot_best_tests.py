import pytest
from source_module import get_histogram

def test_get_histogram_example_one():
    """
    Tests the get_histogram function with the input list from the first doctest example.
    """
    input_list = [3, 3, 2, 1]
    expected_output = {1: 1, 2: 1, 3: 2}
    assert get_histogram(input_list) == expected_output

def test_get_histogram_example_two():
    """
    Tests the get_histogram function with the input list from the second doctest example.
    """
    input_list = [2, 3, 5, 5, 5, 6, 4, 3, 7]
    expected_output = {2: 1, 3: 2, 4: 1, 5: 3, 6: 1, 7: 1}
    assert get_histogram(input_list) == expected_output

def test_get_histogram_empty_list():
    """
    Tests the get_histogram function with an empty list, expecting an empty dictionary.
    """
    input_list = []
    expected_output = {}
    assert get_histogram(input_list) == expected_output

def test_get_histogram_list_with_negative_numbers():
    """
    Tests the get_histogram function with a list containing negative numbers.
    """
    input_list = [-1, 0, -1, 2, 0, -1]
    expected_output = {-1: 3, 0: 2, 2: 1}
    assert get_histogram(input_list) == expected_output

def test_get_histogram_list_with_duplicates_only():
    """
    Tests the get_histogram function with a list where all elements are the same.
    """
    input_list = [10, 10, 10, 10]
    expected_output = {10: 4}
    assert get_histogram(input_list) == expected_output

def test_get_histogram_list_with_all_unique_elements():
    """
    Tests the get_histogram function with a list where all elements are unique.
    """
    input_list = [1, 2, 3, 4]
    expected_output = {1: 1, 2: 1, 3: 1, 4: 1}
    assert get_histogram(input_list) == expected_output

def test_get_histogram_list_with_mixed_types_if_allowed():
    """
    Tests the get_histogram function with a list containing mixed types (int and str).
    Since the implementation uses the elements as dictionary keys, this tests that behavior.
    """
    input_list = [1, 'a', 1, 'b', 'a']
    expected_output = {1: 2, 'a': 2, 'b': 1}
    assert get_histogram(input_list) == expected_output