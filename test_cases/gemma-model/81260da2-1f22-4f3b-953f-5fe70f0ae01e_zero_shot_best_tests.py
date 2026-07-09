from __future__ import annotations
from random import randrange
import pytest
from source_module import quick_sort

def test_quick_sort_empty_list():
    """Test quick_sort with an empty list, expecting an empty list."""
    collection = []
    expected = []
    assert quick_sort(collection) == expected

def test_quick_sort_single_element():
    """Test quick_sort with a single-element list, expecting the list unchanged."""
    collection = [42]
    expected = [42]
    assert quick_sort(collection) == expected

def test_quick_sort_already_sorted_list():
    """Test quick_sort with an already sorted list."""
    collection = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert quick_sort(collection) == expected

def test_quick_sort_reverse_sorted_list():
    """Test quick_sort with a reverse-sorted list."""
    collection = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    assert quick_sort(collection) == expected

def test_quick_sort_with_duplicates():
    """Test quick_sort with a list containing duplicate elements."""
    collection = [0, 5, 3, 2, 2]
    # Known correct value from doctest
    expected = [0, 2, 2, 3, 5]
    result = quick_sort(collection)
    assert result == expected

def test_quick_sort_with_negative_numbers():
    """Test quick_sort with a list containing negative numbers."""
    collection = [-2, 5, 0, -45]
    # Known correct value from doctest
    expected = [-45, -2, 0, 5]
    result = quick_sort(collection)
    assert result == expected

def test_quick_sort_list_with_all_same_elements():
    """Test quick_sort with a list where all elements are identical."""
    collection = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    result = quick_sort(collection)
    assert result == expected

def test_quick_sort_list_with_mixed_positive_and_negative():
    """Test quick_sort with a list containing mixed positive and negative numbers."""
    collection = [-10, 5, -1, 0, 3]
    expected = [-10, -1, 0, 3, 5]
    result = quick_sort(collection)
    assert result == expected

def test_quick_sort_list_with_large_numbers():
    """Test quick_sort with a list containing large numbers."""
    collection = [1000, 1, 500, 100]
    expected = [1, 100, 500, 1000]
    result = quick_sort(collection)
    assert result == expected