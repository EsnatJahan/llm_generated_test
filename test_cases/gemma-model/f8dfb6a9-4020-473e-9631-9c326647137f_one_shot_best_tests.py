import pytest
from source_module import gnome_sort

def test_gnome_sort_empty_list():
    """Test gnome_sort with an empty list."""
    arr = []
    expected = []
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_already_sorted():
    """Test gnome_sort with an already sorted list."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_reverse_sorted():
    """Test gnome_sort with a reverse sorted list (worst case scenario)."""
    arr = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_unsorted_list_small():
    """Test gnome_sort with a small, unsorted list."""
    arr = [3, 1, 2]
    expected = [1, 2, 3]
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_unsorted_list_with_duplicates():
    """Test gnome_sort with a list containing duplicate elements."""
    arr = [5, 2, 5, 1, 2]
    expected = [1, 2, 2, 5, 5]
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_list_with_negative_numbers():
    """Test gnome_sort with a list containing negative numbers."""
    arr = [-5, -2, -8, -1]
    expected = [-8, -5, -2, -1]
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_single_element_list():
    """Test gnome_sort with a list containing only one element."""
    arr = [42]
    expected = [42]
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_list_with_all_same_elements():
    """Test gnome_sort with a list where all elements are the same."""
    arr = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_list_with_large_numbers():
    """Test gnome_sort with larger integer values."""
    arr = [1000, 1, 500, 2000]
    expected = [1, 500, 1000, 2000]
    result = gnome_sort(arr)
    assert result == expected