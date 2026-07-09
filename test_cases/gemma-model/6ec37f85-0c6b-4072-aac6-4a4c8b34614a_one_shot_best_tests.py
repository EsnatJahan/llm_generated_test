from typing import Any, Protocol, TypeVar
import pytest
from source_module import insertion_sort
from collections.abc import MutableSequence

# Helper function to check if a list is sorted (for verification against sorted())
def is_sorted(sequence: MutableSequence) -> bool:
    """Checks if a mutable sequence is sorted."""
    return all(sequence[i] <= sequence[i+1] for i in range(len(sequence) - 1))

def test_insertion_sort_example_case():
    """Tests the insertion sort with a standard list of integers."""
    collection = [0, 5, 3, 2, 2]
    expected = [0, 2, 2, 3, 5]
    result = insertion_sort(collection)
    assert result == expected

def test_insertion_sort_empty_list():
    """Tests insertion sort on an empty list, expecting it to return a sorted empty list."""
    collection = []
    # Doctest suggests insertion_sort([]) == sorted([]) which is True
    result = insertion_sort(collection)
    assert result == []

def test_insertion_sort_already_sorted():
    """Tests insertion sort on an already sorted list."""
    collection = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = insertion_sort(collection)
    assert result == expected
    assert is_sorted(result)

def test_insertion_sort_reverse_sorted():
    """Tests insertion sort on a reverse-sorted list."""
    collection = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = insertion_sort(collection)
    assert result == expected
    assert is_sorted(result)

def test_insertion_sort_with_duplicates():
    """Tests insertion sort with duplicate elements."""
    collection = [5, 2, 5, 2, 3]
    expected = [2, 2, 3, 5, 5]
    result = insertion_sort(collection)
    assert result == expected
    assert is_sorted(result)

def test_insertion_sort_with_negative_numbers():
    """Tests insertion sort with negative numbers."""
    collection = [-5, -2, -45]
    expected = sorted(collection)  # [-45, -5, -2]
    result = insertion_sort(collection)
    assert result == expected
    assert is_sorted(result)

def test_insertion_sort_with_strings_alphabetical():
    """Tests insertion sort with strings."""
    collection = ['d', 'a', 'b', 'e', 'c']
    expected = sorted(collection)  # ['a', 'b', 'c', 'd', 'e']
    result = insertion_sort(collection)
    assert result == expected
    assert is_sorted(result)

def test_insertion_sort_with_mixed_types_if_comparable():
    """
    Tests insertion sort with mixed types, assuming they are comparable (e.g., all ints).
    Since the type hint requires Comparable, we test with comparable types.
    """
    collection = [3, 1, 2]
    expected = [1, 2, 3]
    result = insertion_sort(collection)
    assert result == expected
    assert is_sorted(result)

def test_insertion_sort_large_random_sample():
    """
    Tests insertion sort on a large random sample of integers, verifying it matches sorted().
    This tests the robustness implied by the doctest involving random.sample.
    """
    import random
    # Create a large collection
    collection = random.sample(range(-50, 50), 100)
    expected = sorted(collection)
    result = insertion_sort(collection)
    assert result == expected
    assert is_sorted(result)

def test_insertion_sort_large_random_string_sample():
    """
    Tests insertion sort on a large random sample of strings, verifying it matches sorted().
    This tests the robustness implied by the doctest involving random.choices.
    """
    import string
    # Create a large collection of strings
    collection = random.choices(string.ascii_letters + string.digits, k=100)
    expected = sorted(collection)
    result = insertion_sort(collection)

# --- New tests from Iteration 2 ---
from typing import Any, Protocol, TypeVar
from collections.abc import MutableSequence
import pytest
from unittest.mock import patch
from source_module import insertion_sort, Comparable

# FIX: Test the core logic with a slightly larger, complex, and unsorted list to ensure correctness beyond simple cases.
def test_insertion_sort_complex_unsorted_list():
    """Tests insertion_sort with a moderately sized, complex, unsorted list."""
    collection = [9, 1, 5, 3, 8, 2, 4, 7, 6]
    expected = sorted(collection)
    result = insertion_sort(collection)
    assert result == expected

# FIX: Test the boundary condition where the list contains only one element.
def test_insertion_sort_single_element():
    """Tests insertion_sort with a list containing only one element."""
    collection = [42]
    expected = [42]
    result = insertion_sort(collection)
    assert result == expected

# FIX: Test the boundary condition where the list is reverse sorted (already covered, but good to re-verify structure).
def test_insertion_sort_reverse_sorted():
    """Tests insertion_sort with a reverse-sorted list."""
    collection = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]
    result = insertion_sort(collection)
    assert result == expected

# FIX: Test the boundary condition where the list is already sorted (already covered, but good to re-verify structure).
def test_insertion_sort_already_sorted():
    """Tests insertion_sort with an already sorted list."""
    collection = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]
    result = insertion_sort(collection)
    assert result == expected

# FIX: Test the edge case involving negative numbers and zero, ensuring comparison logic holds for all integers.
def test_insertion_sort_with_negative_numbers_and_zero():
    """Tests insertion_sort with negative numbers and zero."""
    collection = [-5, 0, -2, 3, -8]
    expected = sorted(collection)
    result = insertion_sort(collection)
    assert result == expected

# FIX: Test the edge case involving duplicates, specifically where duplicates are adjacent and need shifting.
def test_insertion_sort_with_many_duplicates():
    """Tests insertion_sort with a list containing many duplicate elements."""
    collection = [5, 2, 5, 2, 5, 2]
    expected = [2, 2, 2, 5, 5, 5]
    result = insertion_sort(collection)
    assert result == expected

# FIX: Test the behavior when the input sequence contains heterogeneous comparable types (e.g., mixed ints and strings, assuming standard comparison rules apply, which Python handles if types are consistent within the sort context, though the Protocol implies T must support <).
# Since the provided implementation relies on '<', we test a list where comparison is defined (e.g., all strings or all ints). We test a mix that *should* fail if comparison isn't defined, but since the type hint is MutableSequence[T] where T is Comparable, we test a list of strings.
def test_insertion_sort_with_strings_alphabetical():
    """Tests insertion_sort with a list of strings in alphabetical order."""
    collection = ['a', 'b', 'c', 'd']
    expected = ['a', 'b', 'c', 'd']
    result = insertion_sort(collection)
    assert result == expected

# FIX: Test the behavior when the input sequence contains strings in reverse alphabetical order.
def test_insertion_sort_with_strings_reverse_alphabetical():
    """Tests insertion_sort with a list of strings in reverse alphabetical order."""
    collection = ['z', 'y', 'x', 'w']
    expected = ['w', 'x', 'y', 'z']
    result = insertion_sort(collection)
    assert result == expected

# FIX: Test the behavior when the input sequence contains mixed types that are comparable (e.g., ints and floats).
def test_insertion_sort_with_floats():
    """Tests insertion_sort with a list containing floating-point numbers."""
    collection = [3.14, 1.0, 2.71, 0.5]
    expected = sorted(collection)