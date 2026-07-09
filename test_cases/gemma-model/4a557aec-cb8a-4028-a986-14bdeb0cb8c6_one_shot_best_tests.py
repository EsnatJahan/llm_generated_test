import pytest
from source_module import counting_sort, counting_sort_string

def test_counting_sort_example_case():
    """Tests counting_sort with a standard list of integers."""
    collection = [0, 5, 3, 2, 2]
    expected = [0, 2, 2, 3, 5]
    assert counting_sort(collection) == expected

def test_counting_sort_empty_list():
    """Tests counting_sort with an empty list."""
    collection = []
    expected = []
    assert counting_sort(collection) == expected

def test_counting_sort_negative_numbers():
    """Tests counting_sort with a list containing negative numbers."""
    collection = [-2, -5, -45]
    expected = [-45, -5, -2]
    assert counting_sort(collection) == expected

def test_counting_sort_with_duplicates():
    """Tests counting_sort with duplicate elements."""
    collection = [4, 1, 4, 2, 1]
    expected = [1, 1, 2, 4, 4]
    assert counting_sort(collection) == expected

def test_counting_sort_with_large_range():
    """Tests counting_sort with a collection spanning a wide range of numbers."""
    collection = [10, -5, 0, 10, -5]
    expected = [-5, -5, 0, 10, 10]
    assert counting_sort(collection) == expected

def test_counting_sort_single_element():
    """Tests counting_sort with a list containing only one element."""
    collection = [42]
    expected = [42]
    assert counting_sort(collection) == expected

def test_counting_sort_with_zero():
    """Tests counting_sort when zero is present."""
    collection = [5, 0, 3, 2, 2]
    expected = [0, 2, 2, 3, 5]
    assert counting_sort(collection) == expected

def test_counting_sort_with_all_same_elements():
    """Tests counting_sort when all elements in the collection are identical."""
    collection = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    assert counting_sort(collection) == expected

def test_counting_sort_with_large_numbers():
    """Tests counting_sort with relatively large positive numbers."""
    collection = [1000, 1, 500]
    expected = [1, 500, 1000]
    assert counting_sort(collection) == expected

def test_counting_sort_string_example():
    """Tests counting_sort_string against the provided doctest example."""
    input_string = "thisisthestring"
    expected_output = 'eghhiiinrsssttt'
    assert counting_sort_string(input_string) == expected_output

def test_counting_sort_string_empty():
    """Tests counting_sort_string with an empty string."""
    input_string = ""
    # If input is "", ords is [], counting_sort([]) returns [], "".join([]) returns ""
    expected_output = ""
    assert counting_sort_string(input_string) == expected_output

def test_counting_sort_string_with_mixed_case():
    """Tests counting_sort_string with mixed case letters."""
    input_string = "AaBb"
    # ord('A')=65, ord('a')=97, ord('B')=66, ord('b')=98
    # Original order of ords: [65, 97, 66, 98]
    # Sorted order of ords: [65, 66, 97, 98]
    # Chars: ['A', 'B', 'a', 'b']
    expected_output = "ABab"
    assert counting_sort_string(input_string) == expected_output