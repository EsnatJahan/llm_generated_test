import pytest
from source_module import cocktail_shaker_sort

def test_sorts_list_with_duplicates_and_mixed_numbers():
    """Tests sorting a list containing duplicates and positive integers."""
    input_list = [4, 5, 2, 1, 2]
    expected_output = [1, 2, 2, 4, 5]
    assert cocktail_shaker_sort(input_list) == expected_output

def test_sorts_list_with_negative_and_zero():
    """Tests sorting a list containing negative numbers and zero."""
    input_list = [-4, 5, 0, 1, 2, 11]
    expected_output = [-4, 0, 1, 2, 5, 11]
    assert cocktail_shaker_sort(input_list) == expected_output

def test_sorts_list_with_floats():
    """Tests sorting a list containing floating-point numbers."""
    input_list = [0.1, -2.4, 4.4, 2.2]
    expected_output = [-2.4, 0.1, 2.2, 4.4]
    # Note: The implementation sorts based on standard comparison, which works for floats.
    assert cocktail_shaker_sort(input_list) == expected_output

def test_sorts_already_sorted_list():
    """Tests sorting a list that is already sorted."""
    input_list = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert cocktail_shaker_sort(input_list) == expected_output

def test_sorts_list_with_negative_integers():
    """Tests sorting a list containing only negative integers."""
    input_list = [-4, -5, -24, -7, -11]
    expected_output = [-24, -11, -7, -5, -4]
    assert cocktail_shaker_sort(input_list) == expected_output

def test_sorts_list_of_strings():
    """Tests sorting a list of strings lexicographically."""
    input_list = ["elderberry", "banana", "date", "apple", "cherry"]
    # Expected order: apple, banana, cherry, date, elderberry
    expected_output = ['apple', 'banana', 'cherry', 'date', 'elderberry']
    assert cocktail_shaker_sort(input_list) == expected_output

def test_sorts_list_with_all_same_elements():
    """Tests sorting a list where all elements are identical."""
    input_list = [5, 5, 5, 5]
    expected_output = [5, 5, 5, 5]
    assert cocktail_shaker_sort(input_list) == expected_output

def test_sorts_empty_list():
    """Tests sorting an empty list."""
    input_list = []
    expected_output = []
    assert cocktail_shaker_sort(input_list) == expected_output

def test_sorts_single_element_list():
    """Tests sorting a list with only one element."""
    input_list = [42]
    expected_output = [42]
    assert cocktail_shaker_sort(input_list) == expected_output

def test_sorts_list_with_negative_and_positive_mixed():
    """Tests a general case with mixed positive and negative numbers."""
    input_list = [-10, 5, -1, 0, 3]
    expected_output = [-10, -1, 0, 3, 5]
    assert cocktail_shaker_sort(input_list) == expected_output