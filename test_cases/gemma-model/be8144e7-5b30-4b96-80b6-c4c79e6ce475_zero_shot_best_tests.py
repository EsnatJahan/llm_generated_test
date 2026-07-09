import pytest
from source_module import pancake_sort

def test_pancake_sort_example_case_with_duplicates():
    """Tests the pancake_sort function with a standard case including duplicates."""
    arr = [0, 5, 3, 2, 2]
    expected = [0, 2, 2, 3, 5]
    assert pancake_sort(arr) == expected

def test_pancake_sort_empty_list():
    """Tests the pancake_sort function with an empty list."""
    arr = []
    expected = []
    assert pancake_sort(arr) == expected

def test_pancake_sort_list_with_negative_numbers():
    """Tests the pancake_sort function with a list containing negative numbers."""
    arr = [-2, -5, -45]
    expected = [-45, -5, -2]
    assert pancake_sort(arr) == expected

def test_pancake_sort_already_sorted_list():
    """Tests the pancake_sort function with an already sorted list."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert pancake_sort(arr) == expected

def test_pancake_sort_reverse_sorted_list():
    """Tests the pancake_sort function with a reverse-sorted list."""
    arr = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    assert pancake_sort(arr) == expected

def test_pancake_sort_single_element_list():
    """Tests the pancake_sort function with a list containing only one element."""
    arr = [42]
    expected = [42]
    assert pancake_sort(arr) == expected

def test_pancake_sort_list_with_all_same_elements():
    """Tests the pancake_sort function with a list where all elements are the same."""
    arr = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    assert pancake_sort(arr) == expected

def test_pancake_sort_list_with_zeros():
    """Tests the pancake_sort function with a list containing zeros."""
    arr = [0, 1, 0, 3]
    expected = [0, 0, 1, 3]
    assert pancake_sort(arr) == expected

def test_pancake_sort_list_with_mixed_positive_and_negative():
    """Tests the pancake_sort function with a mix of positive and negative numbers."""
    arr = [-5, 0, 3, -1]
    expected = [-5, -1, 0, 3]
    assert pancake_sort(arr) == expected