from __future__ import annotations
import pytest
from source_module import radix_sort

def test_radix_sort_example_case():
    """Tests the radix_sort function with the specific example provided in the docstring."""
    input_list = [0, 5, 3, 2, 2]
    expected_output = [0, 2, 2, 3, 5]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_range_of_small_numbers():
    """Tests radix_sort on a list of sequential numbers (0 to 14)."""
    input_list = list(range(15))
    expected_output = sorted(range(15))
    assert radix_sort(input_list) == expected_output

def test_radix_sort_reverse_range():
    """Tests radix_sort on a list generated in reverse order."""
    input_list = list(range(14, -1, -1))
    expected_output = sorted(range(15))
    assert radix_sort(input_list) == expected_output

def test_radix_sort_with_mixed_magnitudes():
    """Tests radix_sort with a mix of small and large numbers."""
    input_list = [1, 100, 10, 1000]
    expected_output = sorted([1, 100, 10, 1000])
    assert radix_sort(input_list) == expected_output

def test_radix_sort_already_sorted():
    """Tests radix_sort on an already sorted list."""
    input_list = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_with_duplicates():
    """Tests radix_sort when the input list contains duplicate elements."""
    input_list = [5, 2, 5, 2, 3]
    expected_output = [2, 2, 3, 5, 5]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_with_zeros():
    """Tests radix_sort when the input list contains zeros."""
    input_list = [0, 10, 0, 5]
    expected_output = [0, 0, 5, 10]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_single_element():
    """Tests radix_sort with a list containing only one element."""
    input_list = [42]
    expected_output = [42]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_empty_list():
    """Tests radix_sort with an empty list."""
    input_list = []
    expected_output = []
    assert radix_sort(input_list) == expected_output

def test_radix_sort_large_numbers():
    """Tests radix_sort with larger numbers to ensure multi-digit sorting works correctly."""
    input_list = [999, 1, 500, 10000]
    expected_output = [1, 500, 999, 10000]
    assert radix_sort(input_list) == expected_output

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import radix_sort

def test_radix_sort_docstring_example_case():
    """
    Test case derived directly from the doctest example: radix_sort([0, 5, 3, 2, 2]) -> [0, 2, 2, 3, 5]
    """
    input_list = [0, 5, 3, 2, 2]
    expected_output = [0, 2, 2, 3, 5]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_range_of_small_numbers():
    """
    Test case derived from doctest: radix_sort(list(range(15))) == sorted(range(15))
    """
    input_list = list(range(15))
    expected_output = sorted(range(15))
    assert radix_sort(input_list) == expected_output

def test_radix_sort_reverse_range():
    """
    Test case derived from doctest: radix_sort(list(range(14,-1,-1))) == sorted(range(15))
    """
    input_list = list(range(14, -1, -1))
    expected_output = sorted(range(15))
    assert radix_sort(input_list) == expected_output

def test_radix_sort_with_mixed_magnitudes():
    """
    Test case derived from doctest: radix_sort([1,100,10,1000]) == sorted([1,100,10,1000])
    """
    input_list = [1, 100, 10, 1000]
    expected_output = sorted([1, 100, 10, 1000])
    assert radix_sort(input_list) == expected_output

def test_radix_sort_already_sorted():
    """
    Test case: Test with an already sorted list to ensure stability and correctness.
    """
    input_list = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_with_duplicates():
    """
    Test case: Test with a list containing duplicates to ensure correct handling in buckets.
    """
    input_list = [5, 1, 5, 2, 1]
    expected_output = [1, 1, 2, 5, 5]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_with_zeros():
    """
    Test case: Test with a list containing zeros to ensure the least significant digit handling works.
    """
    input_list = [0, 10, 0, 5]
    expected_output = [0, 0, 5, 10]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_empty_list():
    """
    Edge case: Test with an empty list. Should return an empty list.
    """
    input_list = []
    expected_output = []
    assert radix_sort(input_list) == expected_output

def test_radix_sort_single_element():
    """
    Edge case: Test with a list containing only one element.
    """
    input_list = [42]
    expected_output = [42]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_large_numbers():
    """
    Edge case: Test with larger numbers to ensure correct handling across multiple passes.
    """
    input_list = [999, 1, 500, 10000]
    expected_output = [1, 500, 999, 10000]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_all_same_number():
    """
    Edge case: Test with a list where all elements are identical.
    """