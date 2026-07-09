from __future__ import annotations
import pytest
from source_module import pigeon_sort

def test_pigeon_sort_example_case():
    """Tests the sorting with a standard mixed list of integers."""
    input_array = [0, 5, 3, 2, 2]
    expected_output = [0, 2, 2, 3, 5]
    assert pigeon_sort(input_array) == expected_output

def test_pigeon_sort_empty_list():
    """Tests the edge case where the input array is empty."""
    input_array = []
    expected_output = []
    assert pigeon_sort(input_array) == expected_output

def test_pigeon_sort_negative_numbers():
    """Tests the sorting with an array containing negative integers."""
    input_array = [-2, -5, -45]
    expected_output = [-45, -5, -2]
    assert pigeon_sort(input_array) == expected_output

def test_pigeon_sort_already_sorted():
    """Tests the case where the input array is already sorted."""
    input_array = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert pigeon_sort(input_array) == expected_output

def test_pigeon_sort_all_same_elements():
    """Tests the case where all elements in the array are identical."""
    input_array = [7, 7, 7, 7]
    expected_output = [7, 7, 7, 7]
    assert pigeon_sort(input_array) == expected_output

def test_pigeon_sort_with_duplicates_and_gaps():
    """Tests a more complex case involving duplicates and gaps."""
    input_array = [10, 1, 5, 1, 10, 3]
    # Min is 1, Max is 10. Range size is 10.
    # Expected sorted: [1, 1, 3, 5, 10, 10]
    expected_output = [1, 1, 3, 5, 10, 10]
    assert pigeon_sort(input_array) == expected_output

def test_pigeon_sort_single_element():
    """Tests the edge case where the input array contains only one element."""
    input_array = [42]
    expected_output = [42]
    assert pigeon_sort(input_array) == expected_output

def test_pigeon_sort_large_range():
    """Tests sorting with a large range of numbers."""
    input_array = [1000, 0, 500, 1000]
    expected_output = [0, 500, 1000, 1000]
    assert pigeon_sort(input_array) == expected_output