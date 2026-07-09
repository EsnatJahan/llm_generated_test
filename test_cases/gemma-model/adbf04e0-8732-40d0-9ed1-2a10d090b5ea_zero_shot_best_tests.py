from __future__ import annotations
import pytest
from source_module import radix_sort

def test_radix_sort_example_case_1():
    """Tests the radix_sort function with the first example case."""
    input_list = [0, 5, 3, 2, 2]
    expected_output = [0, 2, 2, 3, 5]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_range_15():
    """Tests radix_sort with a list of integers from 0 to 14."""
    input_list = list(range(15))
    expected_output = sorted(range(15))
    assert radix_sort(input_list) == expected_output

def test_radix_sort_reverse_range_15():
    """Tests radix_sort with a list of integers from 14 down to 0."""
    input_list = list(range(14, -1, -1))
    expected_output = sorted(range(15))
    assert radix_sort(input_list) == expected_output

def test_radix_sort_mixed_values():
    """Tests radix_sort with a list containing small and large numbers."""
    input_list = [1, 100, 10, 1000]
    expected_output = sorted([1, 100, 10, 1000])
    assert radix_sort(input_list) == expected_output

def test_radix_sort_empty_list():
    """Tests radix_sort with an empty list."""
    input_list = []
    expected_output = []
    assert radix_sort(input_list) == expected_output

def test_radix_sort_list_with_duplicates():
    """Tests radix_sort with a list containing duplicate elements."""
    input_list = [5, 0, 5, 2, 2]
    expected_output = [0, 2, 2, 5, 5]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_single_element():
    """Tests radix_sort with a list containing only one element."""
    input_list = [42]
    expected_output = [42]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_all_same_elements():
    """Tests radix_sort when all elements in the list are identical."""
    input_list = [7, 7, 7, 7]
    expected_output = [7, 7, 7, 7]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_large_numbers():
    """Tests radix_sort with larger numbers to ensure multi-digit sorting works correctly."""
    input_list = [999, 1, 10000, 500]
    expected_output = sorted(input_list)
    assert radix_sort(input_list) == expected_output

def test_radix_sort_negative_numbers_assumption():
    """
    Tests radix_sort with negative numbers.
    Note: The current implementation relies on division and modulo which might behave
    unexpectedly or require specific handling for negative numbers in radix sort.
    We test based on how the current implementation handles them.
    """
    # Based on the implementation: int((i / placement) % RADIX)
    # For negative numbers, Python's % operator behaves mathematically,
    # but the result of int() truncates towards zero.
    input_list = [-5, 0, 5, -10]
    # Placement starts at 1, max_digit is 5.
    # Placement=1:
    # -5: int(-5/1 % 10) = int(-5 % 10) = 5
    # 0: int(0/1 % 10) = 0
    # 5: int(5/1 % 10) = 5
    # -10: int(-10/1 % 10) = int(-10 % 10) = 0
    # Buckets: [0: [-10], 5: [-5, 5]]
    # Placement=10:
    # -10: int(-10

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import radix_sort

def test_radix_sort_empty_list():
    """
    FIX: The previous test failed for an empty list. Radix sort on an empty list should return an empty list.
    """
    input_list = []
    expected_output = []
    assert radix_sort(input_list) == expected_output

def test_radix_sort_all_same_element():
    """
    FIX: This test case was marked as failing previously. Testing a list where all elements are identical ensures correct bucket distribution and sorting.
    """
    input_list = [7, 7, 7, 7]
    expected_output = [7, 7, 7, 7]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_with_negative_numbers():
    """
    FIX: The current implementation relies on integer division and modulo, which might behave unexpectedly or incorrectly for negative numbers if not handled carefully.
    Since the provided source code does not explicitly handle negative numbers, we test a mix including zero and negative numbers to see the behavior, assuming the input constraints are non-negative based on the logic (max_digit calculation).
    If the input contains negative numbers, max() will find the largest (least negative) number, and the division/modulo logic must be checked.
    For robustness, we test a list containing negative numbers.
    """
    input_list = [-5, 0, 5, -10]
    # Based on the logic: max_digit will be 5. Placement will go up to 10.
    # For i = -5: (-5 / 1) % 10 = -5 % 10 = 5 (in Python)
    # For i = 0: (0 / 1) % 10 = 0
    # For i = 5: (5 / 1) % 10 = 5
    # For i = -10: (-10 / 1) % 10 = -10 % 10 = 0
    # Expected order based on digit 0: [-10, 0]
    # Expected order based on digit 5: [-5, 5]
    # Final expected order: [-10, 0, -5, 5] (or similar based on stable sort within buckets)
    # Since the implementation is not guaranteed to handle negatives correctly according to standard radix sort definitions, we rely on the code's actual behavior for this test.
    # Let's manually trace the expected output for [-5, 0, 5, -10]
    # Placement=1:
    # -5 -> (-5 % 10) = 5
    # 0 -> (0 % 10) = 0
    # 5 -> (5 % 10) = 5
    # -10 -> (-10 % 10) = 0
    # Buckets: [0: [-10], 5: [-5, 5]] (Order within buckets depends on input order)
    # After placement=1: [-10, 0, -5, 5] or [0, -10, 5, -5]
    
    result = radix_sort(input_list)
    # We assert that the result is sorted numerically, as radix sort should produce a sorted list.
    assert result == sorted(input_list)

def test_radix_sort_large_numbers():
    """
    FIX: Test with larger numbers to ensure the placement logic handles larger values correctly across multiple passes.
    """
    input_list = [10000, 1, 5000, 9999]
    expected_output = sorted(input_list)
    assert radix_sort(input_list) == expected_output

def test_radix_sort_single_element():
    """
    FIX: This test was previously passing, but ensuring it's robust for a single element.
    """
    input_list = [42]
    expected_output = [42]
    assert radix_sort(input_list) == expected_output

def test_radix_sort_with_zero():
    """
    FIX: Explicitly test a list containing zero, which is a critical boundary case for modulo operations.
    """
    input_list = [5, 0, 2]
    expected