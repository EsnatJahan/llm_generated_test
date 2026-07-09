from __future__ import annotations
import pytest
from source_module import msd_radix_sort, _msd_radix_sort, msd_radix_sort_inplace, _msd_radix_sort_inplace

def test_msd_radix_sort_empty_list():
    """Tests msd_radix_sort with an empty list."""
    assert msd_radix_sort([]) == []

def test_msd_radix_sort_basic_case_1():
    """Tests msd_radix_sort with a simple list of positive integers."""
    # Known correct value: msd_radix_sort([40, 12, 1, 100, 4]) -> [1, 4, 12, 40, 100]
    input_list = [40, 12, 1, 100, 4]
    expected = [1, 4, 12, 40, 100]
    assert msd_radix_sort(input_list) == expected

def test_msd_radix_sort_duplicates():
    """Tests msd_radix_sort with duplicate elements."""
    # Known correct value: msd_radix_sort([123, 345, 123, 80]) -> [80, 123, 123, 345]
    input_list = [123, 345, 123, 80]
    expected = [80, 123, 123, 345]
    assert msd_radix_sort(input_list) == expected

def test_msd_radix_sort_large_numbers():
    """Tests msd_radix_sort with larger, more spread-out numbers."""
    # Known correct value: msd_radix_sort([1209, 834598, 1, 540402, 45]) -> [1, 45, 1209, 540402, 834598]
    input_list = [1209, 834598, 1, 540402, 45]
    expected = [1, 45, 1209, 540402, 834598]
    assert msd_radix_sort(input_list) == expected

def test_msd_radix_sort_with_zero():
    """Tests msd_radix_sort with the number zero (which is positive)."""
    input_list = [10, 0, 5]
    expected = [0, 5, 10]
    assert msd_radix_sort(input_list) == expected

def test_msd_radix_sort_raises_value_error_for_negative():
    """Tests that msd_radix_sort raises ValueError for negative numbers."""
    with pytest.raises(ValueError, match="All numbers must be positive"):
        msd_radix_sort([-1, 34, 45])

def test_msd_radix_sort_with_single_element():
    """Tests msd_radix_sort with a list containing only one element."""
    assert msd_radix_sort([42]) == [42]

def test_msd_radix_sort_with_powers_of_two():
    """Tests sorting with numbers that are powers of two or close to them."""
    input_list = [32, 1, 16]
    expected = [1, 16, 32]
    assert msd_radix_sort(input_list) == expected

def test_msd_radix_sort_with_many_bits():
    """Tests sorting with numbers requiring many bits."""
    input_list = [1, 1024, 2, 512]
    expected = [1, 2, 512, 1024]
    assert msd_radix_sort(input_list) == expected

def test_msd_radix_sort_with_zero_and_small_numbers():
    """Tests sorting a mix of small numbers and zero."""