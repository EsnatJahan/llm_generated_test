import pytest
from source_module import stooge_sort, stooge

def test_stooge_sort_example_case():
    """Tests stooge_sort with the example case provided in the docstring."""
    input_arr = [18.1, 0, -7.1, -1, 2, 2]
    expected_output = [-7.1, -1, 0, 2, 2, 18.1]
    # Since the input contains floats, we expect the output to maintain float types
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_empty_list():
    """Tests stooge_sort with an empty list."""
    input_arr = []
    expected_output = []
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_already_sorted():
    """Tests stooge_sort with an already sorted list."""
    input_arr = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_reverse_sorted():
    """Tests stooge_sort with a reverse sorted list."""
    input_arr = [5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_with_duplicates():
    """Tests stooge_sort with a list containing duplicate elements."""
    input_arr = [5, 2, 5, 1, 2]
    expected_output = [1, 2, 2, 5, 5]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_single_element():
    """Tests stooge_sort with a list containing only one element."""
    input_arr = [42]
    expected_output = [42]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_two_elements():
    """Tests stooge_sort with a list containing exactly two elements."""
    input_arr = [5, 1]
    expected_output = [1, 5]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_with_negative_numbers():
    """Tests stooge_sort with a list containing negative numbers."""
    input_arr = [-5, -10, 0, 3]
    expected_output = [-10, -5, 0, 3]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_with_floats():
    """Tests stooge_sort with a list containing floating-point numbers."""
    input_arr = [3.14, -1.0, 0.5]
    expected_output = [-1.0, 0.5, 3.14]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_with_all_same_elements():
    """Tests stooge_sort when all elements in the list are identical."""
    input_arr = [7, 7, 7, 7]
    expected_output = [7, 7, 7, 7]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_with_large_list():
    """Tests stooge_sort with a moderately large, unsorted list."""
    input_arr = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert stooge_sort(input_arr) == expected_output