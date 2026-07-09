import pytest
from source_module import pancake_sort

def test_pancake_sort_empty_list():
    """Test pancake_sort with an empty list."""
    arr = []
    expected = []
    assert pancake_sort(arr) == expected

def test_pancake_sort_single_element():
    """Test pancake_sort with a single-element list."""
    arr = [5]
    expected = [5]
    assert pancake_sort(arr) == expected

def test_pancake_sort_already_sorted():
    """Test pancake_sort with an already sorted list."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    # Since the implementation mutates the list in place, we check the returned value
    assert pancake_sort(arr) == expected

def test_pancake_sort_reverse_sorted():
    """Test pancake_sort with a reverse sorted list."""
    arr = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    assert pancake_sort(arr) == expected

def test_pancake_sort_random_list_small():
    """Test pancake_sort with a small, randomly ordered list."""
    arr = [3, 1, 4, 2]
    expected = [1, 2, 3, 4]
    assert pancake_sort(arr) == expected

def test_pancake_sort_random_list_larger():
    """Test pancake_sort with a larger, randomly ordered list."""
    arr = [6, 3, 1, 5, 2, 4]
    expected = [1, 2, 3, 4, 5, 6]
    assert pancake_sort(arr) == expected

def test_pancake_sort_list_with_duplicates():
    """Test pancake_sort with a list containing duplicate elements."""
    arr = [3, 1, 3, 2]
    expected = [1, 2, 3, 3]
    assert pancake_sort(arr) == expected

def test_pancake_sort_list_with_negative_numbers():
    """Test pancake_sort with a list containing negative numbers."""
    arr = [-3, 1, -2, 4]
    expected = [-3, -2, 1, 4]
    assert pancake_sort(arr) == expected

def test_pancake_sort_list_with_all_same_elements():
    """Test pancake_sort with a list where all elements are the same."""
    arr = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    assert pancake_sort(arr) == expected