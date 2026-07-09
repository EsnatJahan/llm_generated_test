import pytest
from source_module import shell_sort

def test_shell_sort_empty_list():
    """Test shell_sort with an empty list."""
    arr = []
    expected = []
    assert shell_sort(arr) == expected

def test_shell_sort_already_sorted_list():
    """Test shell_sort with an already sorted list."""
    arr = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    assert shell_sort(arr) == expected

def test_shell_sort_reverse_sorted_list():
    """Test shell_sort with a reverse sorted list."""
    arr = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    assert shell_sort(arr) == expected

def test_shell_sort_general_case_odd_length():
    """Test shell_sort on a general list of odd length."""
    arr = [12, 34, 5, 2, 8, 10]
    # Expected sorted result
    expected = [2, 5, 8, 10, 12, 34]
    assert shell_sort(arr) == expected

def test_shell_sort_general_case_even_length():
    """Test shell_sort on a general list of even length."""
    arr = [64, 34, 25, 12, 22, 8]
    # Expected sorted result
    expected = [8, 12, 22, 25, 34, 64]
    assert shell_sort(arr) == expected

def test_shell_sort_list_with_duplicates():
    """Test shell_sort on a list containing duplicate elements."""
    arr = [5, 2, 5, 1, 2]
    expected = [1, 2, 2, 5, 5]
    assert shell_sort(arr) == expected

def test_shell_sort_list_with_negative_numbers():
    """Test shell_sort on a list containing negative numbers."""
    arr = [-5, 1, -10, 3, 0]
    expected = [-10, -5, 0, 1, 3]
    assert shell_sort(arr) == expected

def test_shell_sort_single_element_list():
    """Test shell_sort with a list containing only one element."""
    arr = [42]
    expected = [42]
    assert shell_sort(arr) == expected

def test_shell_sort_list_with_all_same_elements():
    """Test shell_sort when all elements in the list are the same."""
    arr = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    assert shell_sort(arr) == expected