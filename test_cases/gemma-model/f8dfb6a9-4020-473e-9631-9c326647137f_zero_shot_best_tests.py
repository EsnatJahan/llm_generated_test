import pytest
from source_module import gnome_sort

def test_gnome_sort_empty_list():
    """Test gnome_sort with an empty list."""
    arr = []
    expected = []
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_already_sorted_list():
    """Test gnome_sort with an already sorted list (best case scenario)."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_reverse_sorted_list():
    """Test gnome_sort with a reverse sorted list (worst case scenario)."""
    arr = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_unsorted_list_general():
    """Test gnome_sort with a general unsorted list."""
    arr = [3, 1, 2]
    expected = [1, 2, 3]
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_list_with_duplicates():
    """Test gnome_sort with a list containing duplicate elements."""
    arr = [5, 2, 5, 1, 2]
    expected = [1, 2, 2, 5, 5]
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_single_element_list():
    """Test gnome_sort with a list containing only one element."""
    arr = [42]
    expected = [42]
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_list_with_negative_numbers():
    """Test gnome_sort with a list containing negative numbers."""
    arr = [-5, -2, -8, -1]
    expected = [-8, -5, -2, -1]
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_list_with_zeros():
    """Test gnome_sort with a list containing zeros."""
    arr = [0, 3, 1, 0, 2]
    expected = [0, 0, 1, 2, 3]
    result = gnome_sort(arr)
    assert result == expected

def test_gnome_sort_list_with_all_same_elements():
    """Test gnome_sort with a list where all elements are the same."""
    arr = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    result = gnome_sort(arr)
    assert result == expected