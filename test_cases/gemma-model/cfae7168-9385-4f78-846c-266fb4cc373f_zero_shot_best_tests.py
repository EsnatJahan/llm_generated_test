from __future__ import annotations
import pytest
from source_module import find_min_iterative, find_min_recursive

def test_find_min_iterative_standard_integers():
    """Test find_min_iterative with a list of positive integers."""
    nums = [3, 2, 1]
    assert find_min_iterative(nums) == 1

def test_find_min_iterative_with_negative_numbers():
    """Test find_min_iterative with a list containing negative numbers."""
    nums = [-3, -2, -1]
    assert find_min_iterative(nums) == -3

def test_find_min_iterative_with_mixed_signs_and_zero():
    """Test find_min_iterative with mixed positive, negative, and zero values."""
    nums = [3, -3, 0]
    assert find_min_iterative(nums) == -3

def test_find_min_iterative_with_floats():
    """Test find_min_iterative with a list of floating-point numbers."""
    nums = [3.0, 3.1, 2.9]
    assert find_min_iterative(nums) == 2.9

def test_find_min_iterative_with_large_numbers():
    """Test find_min_iterative with a list containing large numbers."""
    nums = [0, 1, 2, 3, 4, 5, -3, 24, -56]
    assert find_min_iterative(nums) == -56

def test_find_min_iterative_with_single_element():
    """Test find_min_iterative with a list containing only one element."""
    assert find_min_iterative([42]) == 42
    assert find_min_iterative([-10]) == -10

def test_find_min_iterative_empty_list_raises_value_error():
    """Test that find_min_iterative raises ValueError for an empty list."""
    with pytest.raises(ValueError, match="find_min_iterative() arg is an empty sequence"):
        find_min_iterative([])

def test_find_min_iterative_with_floats_and_zero():
    """Test find_min_iterative with floats and zero."""
    nums = [5.5, 0.0, -1.1, 3.3]
    assert find_min_iterative(nums) == -1.1

def test_find_min_iterative_with_duplicate_minimum():
    """Test find_min_iterative when the minimum value appears multiple times."""
    nums = [5, 1, 5, 1]
    assert find_min_iterative(nums) == 1

def test_find_min_recursive_standard_case():
    """Test find_min_recursive on a standard list with correct bounds (0 to len-1)."""
    nums = [1, 3, 5, 7, 9, 2, 4, 6, 8, 10]
    expected_min = min(nums)
    assert find_min_recursive(nums, 0, len(nums) - 1) == expected_min

def test_find_min_recursive_with_negative_numbers():
    """Test find_min_recursive on a list containing negative numbers."""
    nums = [-5, -2, -8, -1]
    expected_min = min(nums)
    assert find_min_recursive(nums, 0, len(nums) - 1) == expected_min

def test_find_min_recursive_with_floats():
    """Test find_min_recursive on a list containing floating-point numbers."""
    nums = [3.1, 2.9, 1.5, 4.0]
    expected_min = min(nums)
    assert find_min_recursive(nums, 0, len(nums) - 1) == expected_min

def test_find_min_recursive_single_element():
    """Test find_min_recursive when the range is a single element (left == right)."""
    nums = [42]
    assert find_min_recursive(nums, 0, 0) == 42

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import find_min_iterative, find_min_recursive

def test_find_min_iterative_empty_list_raises_value_error():
    """
    FIX: This test targets the failing case identified in the status report.
    It verifies that find_min_iterative raises a ValueError when given an empty list,
    as documented in the doctest.
    """
    with pytest.raises(ValueError, match="find_min_iterative() arg is an empty sequence"):
        find_min_iterative([])

def test_find_min_iterative_standard_integers():
    """
    Test case for standard positive integers, covering the normal execution path.
    """
    nums = [3, 2, 1]
    assert find_min_iterative(nums) == 1

def test_find_min_iterative_with_negative_numbers():
    """
    Test case for lists containing negative numbers.
    """
    nums = [-3, -2, -1]
    assert find_min_iterative(nums) == -3

def test_find_min_iterative_with_mixed_signs_and_zero():
    """
    Test case for a list containing positive numbers, negative numbers, and zero.
    """
    nums = [3, -3, 0]
    assert find_min_iterative(nums) == -3

def test_find_min_iterative_with_floats():
    """
    Test case for lists containing floating-point numbers.
    """
    nums = [3.0, 3.1, 2.9]
    assert find_min_iterative(nums) == 2.9

def test_find_min_iterative_with_large_numbers():
    """
    Test case for large numbers to ensure comparison logic holds.
    """
    nums = [1000, 500, 1]
    assert find_min_iterative(nums) == 1

def test_find_min_iterative_with_single_element():
    """
    Test case for a list with only one element.
    """
    assert find_min_iterative([42]) == 42

# --- Tests for find_min_recursive ---

def test_find_min_recursive_standard_case():
    """
    Test case for a standard list where the minimum is found via recursion.
    This covers the main recursive path.
    """
    nums = [1, 3, 5, 7, 9, 2, 4, 6, 8, 10]
    expected = min(nums)
    assert find_min_recursive(nums, 0, len(nums) - 1) == expected

def test_find_min_recursive_with_mixed_signs_and_zero():
    """
    Test case for a list with mixed signs and zero, ensuring correct recursive comparison.
    """
    nums = [3, -3, 0]
    expected = min(nums)
    assert find_min_recursive(nums, 0, len(nums) - 1) == expected

def test_find_min_recursive_with_floats():
    """
    Test case for a list containing floating-point numbers.
    """
    nums = [3.0, 3.1, 2.9]
    expected = min(nums)
    assert find_min_recursive(nums, 0, len(nums) - 1) == expected

def test_find_min_recursive_single_element():
    """
    Test case for a list with a single element (left == right base case).
    """
    assert find_min_recursive([42], 0, 0) == 42

def test_find_min_recursive_empty_list_raises_value_error():
    """
    Test case to verify that find_min_recursive raises ValueError for an empty list,
    as documented in the doctest.
    """
    with pytest.raises(ValueError, match="find_min_recursive() arg is an empty sequence"):
        find_min_recursive([], 0, 0)