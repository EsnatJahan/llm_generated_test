from __future__ import annotations
import pytest
from source_module import find_min_iterative, find_min_recursive

def test_find_min_iterative_basic_integers():
    """Test find_min_iterative with a list of positive integers."""
    nums = [3, 2, 1]
    assert find_min_iterative(nums) == 1

def test_find_min_iterative_with_negatives():
    """Test find_min_iterative with a list containing negative numbers."""
    nums = [-3, -2, -1]
    assert find_min_iterative(nums) == -3

def test_find_min_iterative_with_mixed_signs_and_zero():
    """Test find_min_iterative with mixed signs and zero."""
    nums = [3, -3, 0]
    assert find_min_iterative(nums) == -3

def test_find_min_iterative_with_floats():
    """Test find_min_iterative with a list of floating-point numbers."""
    nums = [3.0, 3.1, 2.9]
    assert find_min_iterative(nums) == 2.9

def test_find_min_iterative_with_complex_list():
    """Test find_min_iterative with a complex list of integers."""
    nums = [0, 1, 2, 3, 4, 5, -3, 24, -56]
    assert find_min_iterative(nums) == -56

def test_find_min_iterative_empty_list_raises_value_error():
    """Test that find_min_iterative raises ValueError for an empty list."""
    with pytest.raises(ValueError, match="find_min_iterative() arg is an empty sequence"):
        find_min_iterative([])

def test_find_min_iterative_single_element():
    """Test find_min_iterative with a list containing a single element."""
    assert find_min_iterative([42]) == 42

def test_find_min_iterative_single_negative_element():
    """Test find_min_iterative with a list containing a single negative element."""
    assert find_min_iterative([-10]) == -10

def test_find_min_iterative_float_comparison():
    """Test find_min_iterative when comparing floats."""
    nums = [1.5, 1.0, 1.50001]
    assert find_min_iterative(nums) == 1.0

def test_find_min_recursive_basic_case():
    """Test find_min_recursive on a standard list using [left, right] indices."""
    nums = [1, 3, 5, 7, 9, 2, 4, 6, 8, 10]
    expected_min = 1
    assert find_min_recursive(nums, 0, len(nums) - 1) == expected_min

def test_find_min_recursive_with_negatives():
    """Test find_min_recursive on a list containing negative numbers."""
    nums = [-5, -1, -10, -3]
    expected_min = -10
    assert find_min_recursive(nums, 0, len(nums) - 1) == expected_min

def test_find_min_recursive_with_floats():
    """Test find_min_recursive on a list containing floating-point numbers."""
    nums = [3.0, 3.1, 2.9]
    expected_min = 2.9
    assert find_min_recursive(nums, 0, len(nums) - 1) == expected_min

def test_find_min_recursive_single_element():
    """Test find_min_recursive when the range is a single element (left == right)."""
    nums = [42]
    assert find_min_recursive(nums, 0, 0) == 42

def test_find_min_recursive_empty_list_raises_value_error():
    """Test that find_min_recursive raises ValueError for an empty list."""
    with pytest.raises(ValueError, match="find_min_recursive() arg is an empty sequence"):
        find_min_recursive([], 0, 0)

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import find_min_iterative, find_min_recursive

def test_find_min_iterative_empty_list_raises_value_error():
    """
    FIX: This test case was failing previously. It verifies that find_min_iterative
    correctly raises a ValueError when given an empty list, as specified in the docstring.
    """
    with pytest.raises(ValueError, match="find_min_iterative() arg is an empty sequence"):
        find_min_iterative([])

def test_find_min_iterative_single_element():
    """
    Tests the iterative function with a list containing only one element.
    This covers a boundary condition for the iterative approach.
    """
    assert find_min_iterative([42]) == 42

def test_find_min_iterative_with_negatives():
    """
    Tests the iterative function with a list containing negative numbers.
    This ensures correct comparison logic handles negative values.
    """
    assert find_min_iterative([-10, -5, -20]) == -20

def test_find_min_iterative_with_mixed_signs_and_zero():
    """
    Tests the iterative function with a list containing positive numbers, negative numbers, and zero.
    This covers the general case described in the doctests.
    """
    assert find_min_iterative([3, -3, 0, 2, 1]) == -3

def test_find_min_iterative_with_floats():
    """
    Tests the iterative function with a list containing floating-point numbers.
    This ensures the function handles float comparisons correctly.
    """
    assert find_min_iterative([3.0, 3.1, 2.9, 1.5]) == 1.5

def test_find_min_iterative_with_complex_list():
    """
    Tests the iterative function with a more complex list of mixed types (int, float, negative).
    This ensures robustness across different numeric types.
    """
    assert find_min_iterative([10, -5.5, 0, 3.14]) == -5.5

# --- Tests for find_min_recursive ---

def test_find_min_recursive_standard_case():
    """
    Tests the recursive function with a standard list of positive integers,
    verifying it returns the correct minimum value.
    """
    nums = [1, 3, 5, 7, 9, 2, 4, 6, 8, 10]
    expected = min(nums)
    assert find_min_recursive(nums, 0, len(nums) - 1) == expected

def test_find_min_recursive_doctest_case_1():
    """
    Tests the recursive function against the first set of doctest examples
    to ensure correctness for various sign combinations.
    """
    test_cases = [
        ([3, 2, 1], min([3, 2, 1])),
        ([-3, -2, -1], min([-3, -2, -1])),
        ([3, -3, 0], min([3, -3, 0])),
        ([3.0, 3.1, 2.9], min([3.0, 3.1, 2.9]))
    ]
    for nums, expected in test_cases:
        assert find_min_recursive(nums, 0, len(nums) - 1) == expected

def test_find_min_recursive_single_element():
    """
    Tests the recursive function when the range covers a single element (left == right).
    This tests the base case for the recursion.
    """
    nums = [42]
    assert find_min_recursive(nums, 0, 0) == 42

def test_find_min_recursive_empty_list_raises_value_error():
    """
    FIX: This test verifies that find_min_recursive correctly raises a ValueError
    when called with an empty list, matching the docstring behavior.
    """
    with pytest.raises(ValueError, match="find_min_recursive() arg is an empty sequence"):
        find_min_recursive([], 0, 0)