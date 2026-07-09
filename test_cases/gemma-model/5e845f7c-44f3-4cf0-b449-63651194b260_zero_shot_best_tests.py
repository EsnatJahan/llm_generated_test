from __future__ import annotations
import pytest
from source_module import pigeon_sort

def test_pigeon_sort_normal_case():
    """Tests the pigeon_sort function with a standard list of integers."""
    input_array = [0, 5, 3, 2, 2]
    expected_output = [0, 2, 2, 3, 5]
    assert pigeon_sort(input_array) == expected_output

def test_pigeon_sort_empty_array():
    """Tests the pigeon_sort function with an empty list."""
    input_array = []
    expected_output = []
    assert pigeon_sort(input_array) == expected_output

def test_pigeon_sort_negative_numbers():
    """Tests the pigeon_sort function with an array containing negative numbers."""
    input_array = [-2, -5, -45]
    expected_output = [-45, -5, -2]
    assert pigeon_sort(input_array) == expected_output

def test_pigeon_sort_all_same_elements():
    """Tests the pigeon_sort function when all elements in the array are the same."""
    input_array = [7, 7, 7, 7]
    expected_output = [7, 7, 7, 7]
    assert pigeon_sort(input_array) == expected_output

def test_pigeon_sort_already_sorted():
    """Tests the pigeon_sort function when the input array is already sorted."""
    input_array = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert pigeon_sort(input_array) == expected_output

def test_pigeon_sort_with_duplicates_and_gaps():
    """Tests the pigeon_sort function with duplicates and elements spread out."""
    input_array = [10, 1, 5, 1, 10, 3]
    # Min=1, Max=10. Range=10. Holes 0 to 10.
    # 1 -> index 0, 10 -> index 9.
    expected_output = [1, 1, 3, 5, 10, 10]
    assert pigeon_sort(input_array) == expected_output

def test_pigeon_sort_single_element():
    """Tests the pigeon_sort function with an array containing only one element."""
    input_array = [42]
    expected_output = [42]
    assert pigeon_sort(input_array) == expected_output

def test_pigeon_sort_with_zero():
    """Tests the pigeon_sort function when zero is present in the array."""
    input_array = [5, 0, 3, 2, 2]
    expected_output = [0, 2, 2, 3, 5]
    assert pigeon_sort(input_array) == expected_output