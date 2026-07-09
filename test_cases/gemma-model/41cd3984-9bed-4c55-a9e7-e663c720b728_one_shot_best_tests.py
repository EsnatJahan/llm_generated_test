import pytest
from source_module import *
import random

def test_is_sorted_already_sorted():
    """Test is_sorted when the array is already sorted in ascending order."""
    arr = [1, 2, 3, 4, 5]
    assert is_sorted(arr) is True

def test_is_sorted_reverse_sorted():
    """Test is_sorted when the array is sorted in descending order."""
    arr = [5, 4, 3, 2, 1]
    assert is_sorted(arr) is False

def test_is_sorted_unsorted():
    """Test is_sorted when the array is unsorted."""
    arr = [1, 3, 2, 5, 4]
    assert is_sorted(arr) is False

def test_is_sorted_empty_array():
    """Test is_sorted with an empty array, which should be considered sorted."""
    arr = []
    assert is_sorted(arr) is True

def test_is_sorted_single_element():
    """Test is_sorted with a single-element array."""
    arr = [42]
    assert is_sorted(arr) is True

def test_bogo_sort_small_sorted_array():
    """Test bogo_sort on a small, already sorted array."""
    arr = [1, 2, 3]
    result = bogo_sort(arr, simulation=False)
    assert result == [1, 2, 3]

def test_bogo_sort_small_unsorted_array():
    """Test bogo_sort on a small, unsorted array (non-simulation)."""
    arr = [3, 1, 2]
    # Since simulation=False, it will run until it finds a sorted state,
    # which might take many shuffles, but the final result must be sorted.
    result = bogo_sort(arr, simulation=False)
    assert is_sorted(result) is True
    assert result == sorted(arr)

def test_bogo_sort_array_with_duplicates():
    """Test bogo_sort on an array containing duplicate elements."""
    arr = [3, 1, 3, 2, 1]
    result = bogo_sort(arr, simulation=False)
    assert is_sorted(result) is True
    assert result == sorted(arr)

def test_bogo_sort_array_with_negative_numbers():
    """Test bogo_sort on an array containing negative numbers."""
    arr = [-5, 1, -2, 0]
    result = bogo_sort(arr, simulation=False)
    assert is_sorted(result) is True
    assert result == sorted(arr)

def test_bogo_sort_single_element():
    """Test bogo_sort on an array with a single element."""
    arr = [99]
    result = bogo_sort(arr, simulation=False)
    assert result == [99]

def test_bogo_sort_large_unsorted_array_simulation():
    """
    Test bogo_sort on a larger, unsorted array with simulation enabled.
    This test is designed to check that the function eventually returns a sorted array.
    We use a small array size to prevent excessively long test runs,
    but we check the final state is sorted.
    """
    arr = [random.randint(1, 100) for _ in range(10)]
    
    # We expect the result to be sorted, regardless of the number of iterations.
    result = bogo_sort(arr, simulation=True)
    
    assert is_sorted(result) is True
    assert len(result) == len(arr)