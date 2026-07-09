from unittest.mock import call
import pytest
from source_module import stoogesort

def test_stoogesort_empty_array():
    """Test stoogesort with an empty array."""
    arr = []
    # stoogesort modifies the array in place, so we check the state after the call.
    stoogesort(arr, 0, -1)
    assert arr == []

def test_stoogesort_single_element():
    """Test stoogesort with a single element."""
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

def test_stoogesort_three_elements_sorted():
    """Test stoogesort with three already sorted elements."""
    arr = [1, 2, 3]
    stoogesort(arr, 0, 2)
    assert arr == [1, 2, 3]

def test_stoogesort_three_elements_reverse_sorted():
    """Test stoogesort with three reverse-sorted elements."""
    arr = [3, 2, 1]
    stoogesort(arr, 0, 2)
    assert arr == [1, 2, 3]

def test_stoogesort_four_elements_random():
    """Test stoogesort with four randomly ordered elements."""
    arr = [4, 1, 3, 2]
    stoogesort(arr, 0, 3)
    assert arr == [1, 2, 3, 4]

def test_stoogesort_five_elements_mixed():
    """Test stoogesort with five mixed elements."""
    arr = [5, 1, 4, 2, 3]
    stoogesort(arr, 0, 4)
    assert arr == [1, 2, 3, 4, 5]

def test_stoogesort_larger_array():
    """Test stoogesort with a larger, unsorted array."""
    arr = [5, 4, 3, 2, 1, 6]
    stoogesort(arr, 0, 5)
    assert arr == [1, 2, 3, 4, 5, 6]

def test_stoogesort_array_with_duplicates():
    """Test stoogesort with an array containing duplicate elements."""
    arr = [3, 1, 3, 2, 1]
    stoogesort(arr, 0, 4)
    assert arr == [1, 1, 2, 3, 3]

def test_stoogesort_already_sorted():
    """Test stoogesort with an already sorted array."""
    arr = [1, 2, 3, 4, 5]
    # Create a copy because stoogesort modifies in place
    arr_copy = list(arr)
    stoogesort(arr_copy, 0, len(arr_copy) - 1)
    assert arr_copy == [1, 2, 3, 4, 5]