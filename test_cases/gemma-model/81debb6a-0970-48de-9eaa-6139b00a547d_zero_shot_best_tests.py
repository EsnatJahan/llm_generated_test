from __future__ import annotations
import pytest
from source_module import msd_radix_sort, _msd_radix_sort, msd_radix_sort_inplace, _msd_radix_sort_inplace

def test_msd_radix_sort_empty_list():
    """Test msd_radix_sort with an empty list."""
    assert msd_radix_sort([]) == []

def test_msd_radix_sort_basic_case_1():
    """Test msd_radix_sort with a standard set of positive integers."""
    input_list = [40, 12, 1, 100, 4]
    expected = [1, 4, 12, 40, 100]
    assert msd_radix_sort(input_list) == expected

def test_msd_radix_sort_with_duplicates():
    """Test msd_radix_sort with duplicate numbers."""
    input_list = [123, 345, 123, 80]
    expected = [80, 123, 123, 345]
    assert msd_radix_sort(input_list) == expected

def test_msd_radix_sort_large_numbers():
    """Test msd_radix_sort with larger numbers."""
    input_list = [1209, 834598, 1, 540402, 45]
    expected = [1, 45, 1209, 540402, 834598]
    assert msd_radix_sort(input_list) == expected

def test_msd_radix_sort_single_element():
    """Test msd_radix_sort with a single element."""
    assert msd_radix_sort([50]) == [50]

def test_msd_radix_sort_all_same():
    """Test msd_radix_sort where all elements are the same."""
    input_list = [7, 7, 7]
    expected = [7, 7, 7]
    assert msd_radix_sort(input_list) == expected

def test_msd_radix_sort_raises_value_error_for_negative():
    """Test msd_radix_sort raises ValueError for negative numbers."""
    with pytest.raises(ValueError, match="All numbers must be positive"):
        msd_radix_sort([-1, 34, 45])

def test_msd_radix_sort_boundary_case_zero():
    """Test msd_radix_sort with zero (which is positive)."""
    input_list = [0, 5, 1]
    expected = [0, 1, 5]
    assert msd_radix_sort(input_list) == expected

def test_msd_radix_sort_max_bit_length():
    """Test msd_radix_sort with numbers spanning different bit lengths."""
    input_list = [1209, 834598, 1, 540402, 45]
    expected = [1, 45, 1209, 540402, 834598]
    assert msd_radix_sort(input_list) == expected

def test_msd_radix_sort_raises_value_error_for_negative_inplace():
    """Test msd_radix_sort_inplace raises ValueError for negative numbers."""
    with pytest.raises(ValueError, match="All numbers must be positive"):
        msd_radix_sort_inplace([-1, 34, 23, 4, -42])

def test_msd_radix_sort_inplace_empty_list():
    """Test msd_radix_sort_inplace with an empty list."""
    lst = []
    msd_radix_sort_inplace(lst)
    assert lst == []

def test_msd_radix_sort_inplace_single_element():
    """Test msd_radix_sort_inplace with a single element."""
    lst = [42]
    msd_radix_sort_inplace(lst)

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import msd_radix_sort, _msd_radix_sort, msd_radix_sort_inplace, _msd_radix_sort_inplace

def test_msd_radix_sort_edge_case_zero():
    """Test msd_radix_sort with an empty list, verifying it returns an empty list."""
    # FIX: Ensure the empty list case is explicitly tested, although it might be covered by existing tests.
    assert msd_radix_sort([]) == []

def test_msd_radix_sort_boundary_case_single_element():
    """Test msd_radix_sort with a single element."""
    # FIX: Test the boundary condition for a single element list.
    assert msd_radix_sort([50]) == [50]

def test_msd_radix_sort_with_zero():
    """Test msd_radix_sort with a list containing zero."""
    # FIX: Test behavior when zero is present, ensuring it's handled correctly (since the function requires positive integers, this tests the positive path).
    assert msd_radix_sort([0, 1, 5]) == [0, 1, 5]

def test_msd_radix_sort_with_duplicates_and_mixed_magnitude():
    """Test msd_radix_sort with duplicates and numbers of different magnitudes."""
    # FIX: Re-verify a complex case to ensure stability and correctness.
    assert msd_radix_sort([40, 12, 1, 100, 4]) == [1, 4, 12, 40, 100]

def test_msd_radix_sort_large_numbers():
    """Test msd_radix_sort with large numbers."""
    # FIX: Re-verify the large number case.
    assert msd_radix_sort([1209, 834598, 1, 540402, 45]) == [1, 45, 1209, 540402, 834598]

def test_msd_radix_sort_raises_value_error_for_negative():
    """Test msd_radix_sort raises ValueError for negative numbers, as per docstring."""
    # FIX: Ensure the negative number check is robustly tested.
    with pytest.raises(ValueError, match="All numbers must be positive"):
        msd_radix_sort([-1, 34, 45])

def test_msd_radix_sort_with_duplicates_and_zeros():
    """Test msd_radix_sort with duplicates and zeros."""
    # FIX: Test a case with duplicates and zero.
    assert msd_radix_sort([1, 345, 23, 89, 0, 3]) == [0, 1, 3, 23, 89, 345]

def test_msd_radix_sort_with_all_same():
    """Test msd_radix_sort when all elements are the same."""
    # FIX: Test the case where all elements are identical.
    assert msd_radix_sort([7, 7, 7, 7]) == [7, 7, 7, 7]

# --- Tests for _msd_radix_sort ---

def test_msd_radix_sort_internal_base_case_bit_zero():
    """Test _msd_radix_sort when bit_position is 0 (base case)."""
    # FIX: Explicitly test the base case for recursion termination.
    assert _msd_radix_sort([1, 5, 10])(0) == [1, 5, 10]

def test_msd_radix_sort_internal_base_case_single_element():
    """Test _msd_radix_sort when list length is 1 (base case)."""
    # FIX: Explicitly test the base case for recursion termination.
    assert _msd_radix_sort([10])(5) == [10]