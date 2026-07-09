from unittest.mock import call
import pytest
from source_module import stoogesort

def test_stoogesort_empty_array():
    """Test stoogesort with an empty array."""
    arr = []
    # stoogesort modifies the array in place, so we check the state after the call
    stoogesort(arr, 0, -1)
    assert arr == []

def test_stoogesort_single_element():
    """Test stoogesort with a single-element array (base case l >= h)."""
    arr = [5]
    stoogesort(arr, 0, 0)
    assert arr == [5]

def test_stoogesort_two_elements_sorted():
    """Test stoogesort with two already sorted elements."""
    arr = [1, 5]
    stoogesort(arr, 0, 1)
    assert arr == [1, 5]

def test_stoogesort_two_elements_unsorted():
    """Test stoogesort with two unsorted elements."""
    arr = [5, 1]
    stoogesort(arr, 0, 1)
    assert arr == [1, 5]

def test_stoogesort_small_array_odd_length():
    """Test stoogesort on a small array of odd length (size 3)."""
    arr = [3, 1, 2]
    stoogesort(arr, 0, 2)
    assert arr == [1, 2, 3]

def test_stoogesort_small_array_even_length():
    """Test stoogesort on a small array of even length (size 4)."""
    arr = [4, 1, 3, 2]
    stoogesort(arr, 0, 3)
    assert arr == [1, 2, 3, 4]

def test_stoogesort_already_sorted_array():
    """Test stoogesort on an already sorted array."""
    arr = [1, 2, 3, 4, 5]
    # We must pass the full range for the initial call
    stoogesort(arr, 0, 4)
    assert arr == [1, 2, 3, 4, 5]

def test_stoogesort_reverse_sorted_array():
    """Test stoogesort on a reverse sorted array."""
    arr = [5, 4, 3, 2, 1]
    stoogesort(arr, 0, 4)
    assert arr == [1, 2, 3, 4, 5]

def test_stoogesort_array_with_duplicates():
    """Test stoogesort on an array containing duplicate elements."""
    arr = [3, 1, 3, 2, 1]
    stoogesort(arr, 0, 4)
    assert arr == [1, 1, 2, 3, 3]

def test_stoogesort_array_with_negative_numbers():
    """Test stoogesort on an array containing negative numbers."""
    arr = [-5, 1, -2, 4, 0]
    stoogesort(arr, 0, 4)
    assert arr == [-5, -2, 0, 1, 4]

def test_stoogesort_large_random_array():
    """Test stoogesort on a larger, randomly ordered array."""
    import random
    data = [random.randint(-100, 100) for _ in range(20)]
    expected = sorted(data)
    
    # Create a copy because stoogesort modifies in place
    arr_copy = list(data)
    stoogesort(arr_copy, 0, len(arr_copy) - 1)
    
    assert arr_copy == expected