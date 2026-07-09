import pytest
from source_module import jump_search
import math

def test_jump_search_target_at_start():
    """Test jump_search when the target is the first element of the array."""
    arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    target = 2
    assert jump_search(arr, target) == 0

def test_jump_search_target_at_end():
    """Test jump_search when the target is the last element of the array."""
    arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    target = 91
    assert jump_search(arr, target) == 9

def test_jump_search_target_in_middle():
    """Test jump_search when the target is in the middle of the array."""
    arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    target = 23
    assert jump_search(arr, target) == 5

def test_jump_search_target_not_present():
    """Test jump_search when the target is not present in the array."""
    arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    target = 10
    assert jump_search(arr, target) == -1

def test_jump_search_empty_array():
    """Test jump_search with an empty array."""
    arr = []
    target = 10
    assert jump_search(arr, target) == -1

def test_jump_search_single_element_found():
    """Test jump_search for an array with a single element where the target is found."""
    arr = [42]
    target = 42
    assert jump_search(arr, target) == 0

def test_jump_search_single_element_not_found():
    """Test jump_search for an array with a single element where the target is not found."""
    arr = [42]
    target = 10
    assert jump_search(arr, target) == -1

def test_jump_search_target_smaller_than_min():
    """Test jump_search when the target is smaller than the smallest element."""
    arr = [10, 20, 30, 40, 50]
    target = 5
    assert jump_search(arr, target) == -1

def test_jump_search_target_larger_than_max():
    """Test jump_search when the target is larger than the largest element."""
    arr = [10, 20, 30, 40, 50]
    target = 55
    assert jump_search(arr, target) == -1

def test_jump_search_perfect_sqrt_length():
    """Test jump_search with an array length that results in an integer block size (e.g., length=9, sqrt=3)."""
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    target = 5
    assert jump_search(arr, target) == 4

def test_jump_search_non_perfect_sqrt_length():
    """Test jump_search with an array length that results in a non-integer block size (e.g., length=10, sqrt=3)."""
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    target = 7
    assert jump_search(arr, target) == 6

def test_jump_search_large_array_found():
    """Test jump_search on a larger array where the target is present."""
    arr = list(range(100))
    target = 50
    assert jump_search(arr, target) == 49

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import jump_search
import math

def test_jump_search_empty_array():
    """
    FIX: This test failed previously. I will test the edge case where the input array is empty.
    The function should handle this gracefully, likely returning -1.
    """
    arr = []
    target = 5
    assert jump_search(arr, target) == -1

def test_jump_search_single_element_found():
    """
    FIX: This test was passing, but I will re-verify the logic for a single element array
    to ensure the block calculation and linear search work correctly.
    """
    arr = [10]
    target = 10
    assert jump_search(arr, target) == 0

def test_jump_search_single_element_not_found():
    """
    FIX: This test was passing, but I will re-verify the logic for a single element array
    where the target is not present.
    """
    arr = [10]
    target = 5
    assert jump_search(arr, target) == -1

def test_jump_search_target_small():
    """
    FIX: This test was listed as failing previously. I will test a case where the target
    is present but requires a small block size calculation.
    """
    # Length = 10, sqrt(10) approx 3.16, block_size = 3
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    target = 5
    # Expected: Should find 5 at index 4
    assert jump_search(arr, target) == 4

def test_jump_search_target_at_end():
    """
    FIX: This test was passing, but I will re-verify the logic for the target being the last element.
    """
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    target = 10
    assert jump_search(arr, target) == 9

def test_jump_search_target_in_middle():
    """
    FIX: This test was passing, but I will re-verify the logic for a target in the middle.
    """
    # Length = 10, block_size = 3
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    target = 6
    # Expected: Should find 6 at index 5
    assert jump_search(arr, target) == 5

def test_jump_search_target_not_present():
    """
    FIX: This test was passing, but I will re-verify the logic for a target not present.
    """
    arr = [1, 3, 5, 7, 9]
    target = 4
    assert jump_search(arr, target) == -1

def test_jump_search_target_at_start():
    """
    FIX: This test was passing, but I will re-verify the logic for the target being the first element.
    """
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    target = 1
    assert jump_search(arr, target) == 0

def test_jump_search_target_at_end_with_small_sqrt():
    """
    FIX: This test covers the boundary condition where the target is the last element,
    and the block size calculation results in a small integer.
    Length = 10, block_size = 3. Target = 10.
    """
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    target = 10
    assert jump_search(arr, target) == 9