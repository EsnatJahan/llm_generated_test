import pytest
from source_module import counting_sort, counting_sort_string

def test_counting_sort_normal_case_positive_integers():
    """Tests counting_sort with a standard list of positive integers."""
    collection = [0, 5, 3, 2, 2]
    expected = [0, 2, 2, 3, 5]
    assert counting_sort(collection) == expected

def test_counting_sort_empty_collection():
    """Tests counting_sort with an empty list."""
    collection = []
    expected = []
    assert counting_sort(collection) == expected

def test_counting_sort_negative_integers():
    """Tests counting_sort with a list containing negative integers."""
    collection = [-2, -5, -45]
    expected = [-45, -5, -2]
    assert counting_sort(collection) == expected

def test_counting_sort_with_duplicates():
    """Tests counting_sort where the input collection contains duplicate elements."""
    collection = [4, 1, 4, 2, 1]
    expected = [1, 1, 2, 4, 4]
    assert counting_sort(collection) == expected

def test_counting_sort_with_large_range():
    """Tests counting_sort with a collection spanning a wide range of numbers."""
    collection = [10, -5, 0, 10, -5]
    expected = [-5, -5, 0, 10, 10]
    assert counting_sort(collection) == expected

def test_counting_sort_single_element():
    """Tests counting_sort with a collection containing only one element."""
    collection = [42]
    expected = [42]
    assert counting_sort(collection) == expected

def test_counting_sort_all_same_elements():
    """Tests counting_sort where all elements in the collection are identical."""
    collection = [7, 7, 7, 7]
    expected = [7, 7, 7, 7]
    assert counting_sort(collection) == expected

def test_counting_sort_with_zero():
    """Tests counting_sort when zero is present in the collection."""
    collection = [5, 0, 3, 2]
    expected = [0, 2, 3, 5]
    assert counting_sort(collection) == expected

def test_counting_sort_with_negative_and_positive():
    """Tests counting_sort with a mix of negative and positive numbers."""
    collection = [-1, 3, -2, 0, 1]
    expected = [-2, -1, 0, 1, 3]
    assert counting_sort(collection) == expected

def test_counting_sort_with_large_negative_numbers():
    """Tests counting_sort with significantly large negative numbers."""
    collection = [-100, -50, -1]
    expected = [-100, -50, -1]
    assert counting_sort(collection) == expected

def test_counting_sort_string_conversion_standard():
    """Tests counting_sort_string with a standard string."""
    input_string = "thisisthestring"
    expected = 'eghhiiinrsssttt'
    assert counting_sort_string(input_string) == expected

def test_counting_sort_string_conversion_empty():
    """Tests counting_sort_string with an empty string."""
    input_string = ""
    # ord([]) is [], counting_sort([]) returns [], chr() on [] is []
    expected = ""
    assert counting_sort_string(input_string) == expected

def test_counting_sort_string_conversion_single_char():
    """Tests counting_sort_string with a single character."""
    input_string = "a"
    # ord("a") is 97. counting_sort([97]) returns [97]. chr(97) is 'a'.
    expected = "a"
    assert counting_sort_string(input_string) == expected

def test_counting_sort_string_conversion_mixed_case():
    """Tests counting_sort_string with mixed case characters."""
    input_string = "AbC"
    # ord('A')=65, ord('b')=98, ord('C')=67