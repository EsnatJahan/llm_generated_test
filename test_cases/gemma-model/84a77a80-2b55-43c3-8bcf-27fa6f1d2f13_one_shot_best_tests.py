import pytest
from source_module import shell_sort

def test_shell_sort_basic_case():
    """Tests shell_sort with a simple reverse-sorted list."""
    input_list = [3, 2, 1]
    expected_output = [1, 2, 3]
    assert shell_sort(input_list) == expected_output

def test_shell_sort_empty_list():
    """Tests shell_sort with an empty list."""
    input_list = []
    expected_output = []
    assert shell_sort(input_list) == expected_output

def test_shell_sort_single_element_list():
    """Tests shell_sort with a list containing a single element."""
    input_list = [1]
    expected_output = [1]
    assert shell_sort(input_list) == expected_output

def test_shell_sort_already_sorted_list():
    """Tests shell_sort with an already sorted list."""
    input_list = [1, 2, 3, 4]
    expected_output = [1, 2, 3, 4]
    # Since the function modifies the list in place and returns it, we check the returned value
    assert shell_sort(input_list) == expected_output

def test_shell_sort_list_with_duplicates():
    """Tests shell_sort with a list containing duplicate elements."""
    input_list = [4, 2, 4, 1, 2]
    expected_output = [1, 2, 2, 4, 4]
    assert shell_sort(input_list) == expected_output

def test_shell_sort_larger_random_list():
    """Tests shell_sort with a larger, unsorted list."""
    input_list = [8, 3, 1, 6, 4, 7, 2, 5]
    expected_output = [1, 2, 3, 4, 5, 6, 7, 8]
    assert shell_sort(input_list) == expected_output

def test_shell_sort_list_with_negative_numbers():
    """Tests shell_sort with a list containing negative numbers."""
    input_list = [-5, 0, 3, -1]
    expected_output = [-5, -1, 0, 3]
    assert shell_sort(input_list) == expected_output

def test_shell_sort_list_with_large_numbers():
    """Tests shell_sort with a list containing larger numbers."""
    input_list = [100, 50, 200, 10]
    expected_output = [10, 50, 100, 200]
    assert shell_sort(input_list) == expected_output