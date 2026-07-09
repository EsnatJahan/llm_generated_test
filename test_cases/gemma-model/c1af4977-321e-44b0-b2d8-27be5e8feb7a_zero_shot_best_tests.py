import pytest
from source_module import gnome_sort

def test_gnome_sort_empty_list():
    """Test gnome_sort with an empty list."""
    input_list = []
    expected_output = []
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_single_element():
    """Test gnome_sort with a list containing a single element."""
    input_list = [42]
    expected_output = [42]
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_already_sorted():
    """Test gnome_sort with an already sorted list."""
    input_list = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_reverse_sorted():
    """Test gnome_sort with a reverse sorted list."""
    input_list = [5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5]
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_example_case_1():
    """Test gnome_sort with the first doctest example case."""
    input_list = [0, 5, 3, 2, 2]
    expected_output = [0, 2, 2, 3, 5]
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_example_case_2_negative_numbers():
    """Test gnome_sort with negative numbers, based on doctest."""
    input_list = [-2, -5, -45]
    expected_output = [-45, -5, -2]
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_with_duplicates():
    """Test gnome_sort with a list containing duplicates."""
    input_list = [5, 1, 5, 2, 1]
    expected_output = [1, 1, 2, 5, 5]
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_with_all_same_elements():
    """Test gnome_sort with a list where all elements are the same."""
    input_list = [7, 7, 7, 7]
    expected_output = [7, 7, 7, 7]
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_with_mixed_types_comparable():
    """Test gnome_sort with a list of integers."""
    input_list = [10, 1, 5, 2]
    expected_output = [1, 2, 5, 10]
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_with_strings():
    """Test gnome_sort with a list of strings."""
    input_list = ["c", "a", "b"]
    expected_output = ["a", "b", "c"]
    assert gnome_sort(input_list) == expected_output

def test_gnome_sort_large_random_list():
    """Test gnome_sort with a larger, randomly ordered list."""
    import random
    data = [random.randint(0, 100) for _ in range(15)]
    # Create a copy because gnome_sort modifies the list in place
    input_list = list(data)
    
    # Calculate expected result using Python's built-in sort for verification
    expected_output = sorted(input_list)
    
    result = gnome_sort(input_list)
    assert result == expected_output