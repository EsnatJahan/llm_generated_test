from typing import Any, Protocol, TypeVar
from collections.abc import MutableSequence
import pytest
from source_module import insertion_sort


def test_insertion_sort_basic_integers():
    """Tests insertion_sort with a standard list of integers."""
    collection = [0, 5, 3, 2, 2]
    expected = [0, 2, 2, 3, 5]
    result = insertion_sort(collection)
    assert result == expected

def test_insertion_sort_empty_list():
    """Tests insertion_sort with an empty list, expecting it to return a sorted empty list."""
    collection = []
    # Based on doctest: insertion_sort([]) == sorted([]) == True
    result = insertion_sort(collection)
    assert result == []

def test_insertion_sort_already_sorted():
    """Tests insertion_sort with an already sorted list."""
    collection = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = insertion_sort(collection)
    assert result == expected

def test_insertion_sort_reverse_sorted():
    """Tests insertion_sort with a reverse-sorted list."""
    collection = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = insertion_sort(collection)
    assert result == expected

def test_insertion_sort_with_duplicates():
    """Tests insertion_sort with a list containing duplicate elements."""
    collection = [4, 1, 4, 2, 1]
    expected = [1, 1, 2, 4, 4]
    result = insertion_sort(collection)
    assert result == expected

def test_insertion_sort_with_negative_numbers():
    """Tests insertion_sort with negative integers."""
    collection = [-2, -5, -45]
    expected = sorted(collection)
    result = insertion_sort(collection)
    assert result == expected

def test_insertion_sort_with_mixed_signs():
    """Tests insertion_sort with a mix of positive and negative integers."""
    collection = [5, -2, 0, 3, -8]
    expected = sorted(collection)
    result = insertion_sort(collection)
    assert result == expected

def test_insertion_sort_with_strings_alphabetical():
    """Tests insertion_sort with a list of strings that need sorting."""
    collection = ['d', 'a', 'b', 'e', 'c']
    expected = sorted(collection)
    result = insertion_sort(collection)
    assert result == expected

def test_insertion_sort_with_strings_mixed_case():
    """Tests insertion_sort with strings where case matters for comparison (standard string comparison)."""
    collection = ['z', 'a', 'B', 'c']
    # Standard string comparison: 'B' < 'c' < 'a' < 'z' (ASCII order)
    expected = sorted(collection)
    result = insertion_sort(collection)
    assert result == expected

def test_insertion_sort_with_mixed_characters():
    """Tests insertion_sort with a list of mixed characters."""
    collection = ['z', 'a', 'b', 'e', 'c']
    expected = sorted(collection)
    result = insertion_sort(collection)
    assert result == expected

def test_insertion_sort_with_large_range_random_integers():
    """
    Tests insertion_sort with a large random sample of integers.
    This tests the robustness against larger inputs, relying on the property
    that it should match the built-in sorted function.
    """
    import random
    # Create a large collection
    collection = random.sample(range(-50, 50), 100)
    expected = sorted(collection)
    result = insertion_sort(collection)
    assert result == expected

def test_insertion_sort_with_large_range_random_strings():
    """
    Tests insertion_sort with a large random sample of strings.
    This tests the robustness against larger inputs, relying on the property
    that it should match the built-in sorted function.
    """
    import random
    import string
    # Create a large collection
    collection = random.choices(string.ascii_letters + string.digits, k=100)
    expected = sorted(collection)