import pytest
from source_module import gnome_sort

def test_gnome_sort_example_case_1():
    """Tests the gnome_sort algorithm with a standard unsorted list."""
    input_list = [0, 5, 3, 2, 2]
    expected_output = [0, 2, 2, 3, 5]
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_empty_list():
    """Tests the gnome_sort algorithm with an empty list."""
    input_list = []
    expected_output = []
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_already_sorted():
    """Tests the gnome_sort algorithm with an already sorted list."""
    input_list = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    # Since the function modifies the list in place and returns it, we check the returned list.
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_list_with_negatives():
    """Tests the gnome_sort algorithm with a list containing negative numbers."""
    input_list = [-2, -5, -45]
    expected_output = [-45, -5, -2]
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_list_with_duplicates():
    """Tests the gnome_sort algorithm with a list containing duplicate elements."""
    input_list = [5, 1, 5, 2, 1]
    expected_output = [1, 1, 2, 5, 5]
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_single_element_list():
    """Tests the gnome_sort algorithm with a list containing only one element."""
    input_list = [42]
    expected_output = [42]
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_list_with_mixed_types_comparable():
    """Tests the gnome_sort algorithm with a list of integers."""
    input_list = [5, 1, 4, 2, 8]
    expected_output = [1, 2, 4, 5, 8]
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_string_list_from_doctest():
    """Tests the gnome_sort algorithm using the specific doctest case involving sets and strings."""
    # Input derived from: "".join(gnome_sort(list(set("Gnomes are stupid!")))) == ' !Gadeimnoprstu'
    input_set = set("Gnomes are stupid!")
    input_list = list(input_set)
    
    # The expected output is the sorted list of unique characters: [' ', '!', 'G', 'a', 'd', 'e', 'i', 'm', 'n', 'o', 'p', 'r', 's', 't', 'u']
    # Sorted order: ' !Gadeimnoprstu'
    expected_output = [' ', '!', 'G', 'a', 'd', 'e', 'i', 'm', 'n', 'o', 'p', 'r', 's', 't', 'u']
    
    # Note: Since the input list is derived from a set, the order of elements in the input list is arbitrary, 
    # but the sort should produce the lexicographically sorted list of those unique characters.
    assert gnome_sort(input_list) == expected_output