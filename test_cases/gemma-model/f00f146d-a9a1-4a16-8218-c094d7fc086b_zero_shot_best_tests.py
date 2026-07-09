import pytest
from source_module import selection_sort

def test_selection_sort_basic_case():
    """Test selection_sort with a standard, unsorted list."""
    arr = [64, 25, 12, 22, 11]
    expected = [11, 12, 22, 25, 64]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_already_sorted():
    """Test selection_sort with an already sorted list."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_reverse_sorted():
    """Test selection_sort with a reverse-sorted list."""
    arr = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_with_duplicates():
    """Test selection_sort with a list containing duplicate elements."""
    arr = [5, 2, 8, 2, 5]
    expected = [2, 2, 5, 5, 8]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_empty_list():
    """Test selection_sort with an empty list."""
    arr = []
    expected = []
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_single_element():
    """Test selection_sort with a list containing only one element."""
    arr = [42]
    expected = [42]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_with_negative_numbers():
    """Test selection_sort with a list containing negative numbers."""
    arr = [-5, 3, -10, 0]
    expected = [-10, -5, 0, 3]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_with_all_same_elements():
    """Test selection_sort with a list where all elements are identical."""
    arr = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_with_mixed_types_integers():
    """Test selection_sort with a list of integers."""
    arr = [3, 1, 4, 1, 5, 9, 2, 6]
    expected = [1, 1, 2, 3, 4, 5, 6, 9]
    result = selection_sort(arr)
    assert result == expected

def test_selection_sort_simulation_mode():
    """Test selection_sort when simulation=True, checking the return value is still correct."""
    arr = [3, 1, 2]
    # We check the return value first, as the function modifies the list in place
    expected = [1, 2, 3]
    result = selection_sort(arr, simulation=True)
    assert result == expected

def test_selection_sort_simulation_mode_with_duplicates():
    """Test selection_sort when simulation=True with duplicates."""
    arr = [5, 2, 8, 2, 5]
    expected = [2, 2, 5, 5, 8]
    result = selection_sort(arr, simulation=True)
    assert result == expected