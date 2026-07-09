import pytest
from source_module import shell_sort

def test_shell_sort_empty_list():
    """Test shell_sort with an empty list."""
    arr = []
    expected = []
    result = shell_sort(arr)
    assert result == expected

def test_shell_sort_already_sorted_list():
    """Test shell_sort with an already sorted list."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = shell_sort(arr)
    assert result == expected

def test_shell_sort_reverse_sorted_list():
    """Test shell_sort with a reverse sorted list."""
    arr = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = shell_sort(arr)
    assert result == expected

def test_shell_sort_list_with_duplicates():
    """Test shell_sort with a list containing duplicate elements."""
    arr = [4, 2, 4, 1, 2]
    expected = [1, 2, 2, 4, 4]
    result = shell_sort(arr)
    assert result == expected

def test_shell_sort_list_with_negative_numbers():
    """Test shell_sort with a list containing negative numbers."""
    arr = [-5, 2, -1, 4, 0]
    expected = [-5, -1, 0, 2, 4]
    result = shell_sort(arr)
    assert result == expected

def test_shell_sort_list_with_all_same_elements():
    """Test shell_sort with a list where all elements are the same."""
    arr = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    result = shell_sort(arr)
    assert result == expected

def test_shell_sort_list_with_large_elements():
    """Test shell_sort with a list containing larger numbers."""
    arr = [100, 50, 25, 75]
    expected = [25, 50, 75, 100]
    result = shell_sort(arr)
    assert result == expected

def test_shell_sort_list_with_random_order():
    """Test shell_sort with a general unsorted list."""
    arr = [8, 3, 1, 6, 4, 2]
    expected = [1, 2, 3, 4, 6, 8]
    result = shell_sort(arr)
    assert result == expected

def test_shell_sort_list_with_single_element():
    """Test shell_sort with a list containing only one element."""
    arr = [42]
    expected = [42]
    result = shell_sort(arr)
    assert result == expected

def test_shell_sort_list_with_two_elements():
    """Test shell_sort with a list containing two elements."""
    arr = [3, 1]
    expected = [1, 3]
    result = shell_sort(arr)
    assert result == expected

def test_shell_sort_list_with_odd_length():
    """Test shell_sort with an odd-length list."""
    arr = [5, 1, 4, 2, 8]
    expected = [1, 2, 4, 5, 8]
    result = shell_sort(arr)
    assert result == expected

def test_shell_sort_list_with_even_length():
    """Test shell_sort with an even-length list."""
    arr = [6, 3, 5, 1, 4, 2]
    expected = [1, 2, 3, 4, 5, 6]
    result = shell_sort(arr)
    assert result == expected