import pytest
from source_module import stooge_sort, stooge

def test_stooge_sort_example_case():
    """
    Tests stooge_sort with the example case provided in the docstring.
    """
    input_arr = [18.1, 0, -7.1, -1, 2, 2]
    expected_output = [-7.1, -1, 0, 2, 2, 18.1]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_empty_list():
    """
    Tests stooge_sort with an empty list, which should return an empty list.
    """
    input_arr = []
    expected_output = []
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_already_sorted():
    """
    Tests stooge_sort with an already sorted list.
    """
    input_arr = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_reverse_sorted():
    """
    Tests stooge_sort with a reverse sorted list.
    """
    input_arr = [5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_with_duplicates():
    """
    Tests stooge_sort with a list containing duplicate elements.
    """
    input_arr = [3, 1, 3, 1, 2]
    expected_output = [1, 1, 2, 3, 3]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_single_element():
    """
    Tests stooge_sort with a list containing only a single element.
    """
    input_arr = [42]
    expected_output = [42]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_two_elements_swapped():
    """
    Tests stooge_sort with two elements that need swapping.
    """
    input_arr = [5, 1]
    expected_output = [1, 5]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_two_elements_correctly_ordered():
    """
    Tests stooge_sort with two elements already in correct order.
    """
    input_arr = [1, 5]
    expected_output = [1, 5]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_with_negative_numbers():
    """
    Tests stooge_sort with a list containing negative numbers.
    """
    input_arr = [-5, -10, 0]
    expected_output = [-10, -5, 0]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_with_mixed_signs():
    """
    Tests stooge_sort with a list containing mixed positive and negative numbers.
    """
    input_arr = [-10, 5, -1, 0]
    expected_output = [-10, -1, 0, 5]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_odd_length():
    """
    Tests stooge_sort with an odd-length list.
    """
    input_arr = [5, 2, 8, 1, 9]
    expected_output = [1, 2, 5, 8, 9]
    assert stooge_sort(input_arr) == expected_output

def test_stooge_sort_even_length():
    """
    Tests stooge_sort with an even-length list.
    """
    input_arr = [4, 1, 3, 2]