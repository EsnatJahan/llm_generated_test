import pytest
from source_module import exchange_sort

def test_exchange_sort_empty_list():
    """Test exchange_sort with an empty list."""
    arr = []
    expected = []
    result = exchange_sort(arr)
    assert result == expected

def test_exchange_sort_already_sorted_list():
    """Test exchange_sort with an already sorted list."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = exchange_sort(arr)
    assert result == expected

def test_exchange_sort_reverse_sorted_list():
    """Test exchange_sort with a reverse sorted list."""
    arr = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = exchange_sort(arr)
    assert result == expected

def test_exchange_sort_list_with_duplicates():
    """Test exchange_sort with a list containing duplicate elements."""
    arr = [3, 1, 3, 2, 1]
    expected = [1, 1, 2, 3, 3]
    result = exchange_sort(arr)
    assert result == expected

def test_exchange_sort_list_with_negative_numbers():
    """Test exchange_sort with a list containing negative numbers."""
    arr = [-5, 2, -10, 0, 3]
    expected = [-10, -5, 0, 2, 3]
    result = exchange_sort(arr)
    assert result == expected

def test_exchange_sort_list_with_mixed_numbers():
    """Test exchange_sort with a list containing positive, negative, and zero."""
    arr = [5, -2, 0, 1, -4]
    expected = [-4, -2, 0, 1, 5]
    result = exchange_sort(arr)
    assert result == expected

def test_exchange_sort_single_element_list():
    """Test exchange_sort with a list containing only one element."""
    arr = [42]
    expected = [42]
    result = exchange_sort(arr)
    assert result == expected

def test_exchange_sort_list_with_all_same_elements():
    """Test exchange_sort with a list where all elements are the same."""
    arr = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    result = exchange_sort(arr)
    assert result == expected