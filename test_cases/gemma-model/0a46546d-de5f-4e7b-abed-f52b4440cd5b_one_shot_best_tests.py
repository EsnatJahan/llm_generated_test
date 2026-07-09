import pytest
from source_module import cocktail_shaker_sort

def test_cocktail_shaker_sort_example_with_duplicates():
    """Tests the sort with a list containing duplicates."""
    input_list = [4, 5, 2, 1, 2]
    expected_output = [1, 2, 2, 4, 5]
    assert cocktail_shaker_sort(input_list) == expected_output

def test_cocktail_shaker_sort_with_negative_and_zero():
    """Tests the sort with negative numbers and zero."""
    input_list = [-4, 5, 0, 1, 2, 11]
    expected_output = [-4, 0, 1, 2, 5, 11]
    assert cocktail_shaker_sort(input_list) == expected_output

def test_cocktail_shaker_sort_with_floats():
    """Tests the sort with floating-point numbers."""
    input_list = [0.1, -2.4, 4.4, 2.2]
    expected_output = [-2.4, 0.1, 2.2, 4.4]
    # Note: Floating point comparisons can be tricky, but we rely on the doctest expectation.
    assert cocktail_shaker_sort(input_list) == expected_output

def test_cocktail_shaker_sort_already_sorted():
    """Tests the sort on an already sorted list."""
    input_list = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert cocktail_shaker_sort(input_list) == expected_output

def test_cocktail_shaker_sort_with_negative_integers():
    """Tests the sort with a list of negative integers."""
    input_list = [-4, -5, -24, -7, -11]
    expected_output = [-24, -11, -7, -5, -4]
    assert cocktail_shaker_sort(input_list) == expected_output

def test_cocktail_shaker_sort_with_strings():
    """Tests the sort with a list of strings."""
    input_list = ["elderberry", "banana", "date", "apple", "cherry"]
    expected_output = ['apple', 'banana', 'cherry', 'date', 'elderberry']
    assert cocktail_shaker_sort(input_list) == expected_output

def test_cocktail_shaker_sort_empty_list():
    """Tests the sort on an empty list."""
    input_list = []
    expected_output = []
    assert cocktail_shaker_sort(input_list) == expected_output

def test_cocktail_shaker_sort_single_element():
    """Tests the sort on a list with a single element."""
    input_list = [42]
    expected_output = [42]
    assert cocktail_shaker_sort(input_list) == expected_output

def test_cocktail_shaker_sort_list_with_all_same_elements():
    """Tests the sort when all elements are identical."""
    input_list = [5, 5, 5, 5]
    expected_output = [5, 5, 5, 5]
    assert cocktail_shaker_sort(input_list) == expected_output

def test_cocktail_shaker_sort_reverse_sorted():
    """Tests the sort on a reverse-sorted list."""
    input_list = [5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5]
    assert cocktail_shaker_sort(input_list) == expected_output