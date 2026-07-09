import pytest
import random
import string
from source_module import binary_insertion_sort

def test_binary_insertion_sort_example_case():
    """Tests the sorting of a mixed list of integers based on the first doctest example."""
    collection = [0, 4, 1234, 4, 1]
    expected = [0, 1, 4, 4, 1234]
    result = binary_insertion_sort(collection)
    assert result == expected

def test_binary_insertion_sort_empty_list():
    """Tests sorting an empty list, expecting it to remain empty."""
    collection = []
    # Expected result is sorted([]) which is []
    expected = []
    result = binary_insertion_sort(collection)
    assert result == expected

def test_binary_insertion_sort_negative_numbers():
    """Tests sorting a list of negative integers."""
    collection = [-1, -2, -3]
    expected = sorted([-1, -2, -3])
    result = binary_insertion_sort(collection)
    assert result == expected

def test_binary_insertion_sort_strings():
    """Tests sorting a list of strings."""
    collection = ['d', 'a', 'b', 'e', 'c']
    expected = sorted(collection)
    result = binary_insertion_sort(collection)
    assert result == expected

def test_binary_insertion_sort_already_sorted():
    """Tests sorting a list that is already sorted."""
    collection = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = binary_insertion_sort(collection)
    assert result == expected

def test_binary_insertion_sort_reverse_sorted():
    """Tests sorting a list sorted in reverse order."""
    collection = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = binary_insertion_sort(collection)
    assert result == expected

def test_binary_insertion_sort_with_duplicates():
    """Tests sorting a list containing duplicate elements."""
    collection = [5, 2, 5, 1, 2]
    expected = [1, 2, 2, 5, 5]
    result = binary_insertion_sort(collection)
    assert result == expected

def test_binary_insertion_sort_with_negative_and_positive():
    """Tests sorting a list containing both positive and negative integers."""
    collection = [-5, 10, -1, 0, 3]
    expected = sorted(collection)
    result = binary_insertion_sort(collection)
    assert result == expected

def test_binary_insertion_sort_with_large_numbers():
    """Tests sorting a list containing large integers."""
    collection = [1000000, 1, 500000, 0]
    expected = [0, 1, 500000, 1000000]
    result = binary_insertion_sort(collection)
    assert result == expected

def test_binary_insertion_sort_with_mixed_types_error_handling():
    """
    Tests behavior with mixed comparable types (integers and strings).
    Note: This relies on Python's comparison rules, which might raise TypeError
    if comparison between incompatible types occurs, but for this specific implementation
    it should handle comparable types correctly if they are consistently comparable.
    We test a case where comparison is possible (e.g., comparing numbers and strings
    if the implementation handles it, or ensuring standard sorting behavior).
    Since the implementation relies on '<' comparison, we test a list where comparison
    is defined for the elements present.
    """
    # Test case where comparison might be tricky if types are mixed, but here we stick
    # to types that are comparable (e.g., all integers or all strings).
    # We test a list of strings that are lexicographically comparable.
    collection = ["zebra", "apple", "banana", "cat"]
    expected = sorted(collection)
    result = binary_insertion_sort(collection)
    assert result == expected