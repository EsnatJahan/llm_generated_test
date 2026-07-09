import pytest
from source_module import dutch_national_flag_sort

def test_dutch_national_flag_sort_empty_list():
    """Test sorting an empty list."""
    assert dutch_national_flag_sort([]) == []

def test_dutch_national_flag_sort_single_element_zero():
    """Test sorting a list with a single element which is 0."""
    assert dutch_national_flag_sort([0]) == [0]

def test_dutch_national_flag_sort_single_element_one():
    """Test sorting a list with a single element which is 1."""
    assert dutch_national_flag_sort([1]) == [1]

def test_dutch_national_flag_sort_single_element_two():
    """Test sorting a list with a single element which is 2."""
    assert dutch_national_flag_sort([2]) == [2]

def test_dutch_national_flag_sort_example_case_1():
    """Test sorting a mixed sequence of 0s, 1s, and 2s."""
    input_sequence = [2, 1, 0, 0, 1, 2]
    expected_output = [0, 0, 1, 1, 2, 2]
    assert dutch_national_flag_sort(input_sequence) == expected_output

def test_dutch_national_flag_sort_example_case_2_complex():
    """Test sorting a longer, more complex sequence of 0s, 1s, and 2s."""
    input_sequence = [0, 1, 1, 0, 1, 2, 1, 2, 0, 0, 0, 1]
    expected_output = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 2, 2]
    assert dutch_national_flag_sort(input_sequence) == expected_output

def test_dutch_national_flag_sort_already_sorted():
    """Test sorting a sequence that is already sorted."""
    input_sequence = [0, 0, 1, 1, 2, 2]
    expected_output = [0, 0, 1, 1, 2, 2]
    # Since the function modifies the list in place, we check the returned list
    assert dutch_national_flag_sort(input_sequence) == expected_output

def test_dutch_national_flag_sort_all_same_value():
    """Test sorting a sequence containing only one type of value (e.g., all 1s)."""
    input_sequence = [1, 1, 1, 1]
    expected_output = [1, 1, 1, 1]
    assert dutch_national_flag_sort(input_sequence) == expected_output

def test_dutch_national_flag_sort_all_same_value_zero():
    """Test sorting a sequence containing only 0s."""
    input_sequence = [0, 0, 0]
    expected_output = [0, 0, 0]
    assert dutch_national_flag_sort(input_sequence) == expected_output

def test_dutch_national_flag_sort_all_same_value_two():
    """Test sorting a sequence containing only 2s."""
    input_sequence = [2, 2, 2]
    expected_output = [2, 2, 2]
    assert dutch_national_flag_sort(input_sequence) == expected_output

def test_dutch_national_flag_sort_with_duplicates_and_mixed_order():
    """Test a sequence with various duplicates and mixed ordering."""
    input_sequence = [2, 0, 1, 2, 0, 1, 0]
    expected_output = [0, 0, 0, 1, 1, 2, 2]
    assert dutch_national_flag_sort(input_sequence) == expected_output

def test_dutch_national_flag_sort_with_boundary_conditions():
    """Test a sequence that pushes the boundaries of the algorithm (e.g., starting with 2s)."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import dutch_national_flag_sort

def test_dutch_national_flag_sort_empty_list():
    """Test case for an empty input list, verifying it returns an empty list."""
    # FIX: This test is likely already passing, but explicitly testing the documented case.
    assert dutch_national_flag_sort([]) == []

def test_dutch_national_flag_sort_single_element_zero():
    """Test case for a list containing only 0."""
    # FIX: This test is likely already passing, but explicitly testing the documented case.
    assert dutch_national_flag_sort([0]) == [0]

def test_dutch_national_flag_sort_single_element_one():
    """Test case for a list containing only 1."""
    # FIX: This test is likely already passing, but explicitly testing the documented case.
    assert dutch_national_flag_sort([1]) == [1]

def test_dutch_national_flag_sort_single_element_two():
    """Test case for a list containing only 2."""
    # FIX: This test is likely already passing, but explicitly testing the documented case.
    assert dutch_national_flag_sort([2]) == [2]

def test_dutch_national_flag_sort_example_case_1():
    """Test case for a mixed sequence [2, 1, 0, 0, 1, 2] based on doctest."""
    # FIX: This test is likely already passing, but explicitly testing the documented case.
    assert dutch_national_flag_sort([2, 1, 0, 0, 1, 2]) == [0, 0, 1, 1, 2, 2]

def test_dutch_national_flag_sort_example_case_2_complex():
    """Test case for a longer complex sequence based on doctest."""
    # FIX: This test is likely already passing, but explicitly testing the documented case.
    assert dutch_national_flag_sort([0, 1, 1, 0, 1, 2, 1, 2, 0, 0, 0, 1]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 2, 2]

def test_dutch_national_flag_sort_already_sorted():
    """Test case for an already sorted sequence [0, 1, 2, 2]."""
    # FIX: This test is likely already passing, but explicitly testing a simple sorted case.
    assert dutch_national_flag_sort([0, 1, 2, 2]) == [0, 1, 2, 2]

def test_dutch_national_flag_sort_all_zeros():
    """Test case to ensure all zeros are correctly grouped."""
    # FIX: This test covers the case where the sequence is all the same value (0).
    assert dutch_national_flag_sort([0, 0, 0, 0]) == [0, 0, 0, 0]

def test_dutch_national_flag_sort_all_twos():
    """Test case to ensure all twos are correctly grouped."""
    # FIX: This test covers the case where the sequence is all the same value (2).
    assert dutch_national_flag_sort([2, 2, 2, 2]) == [2, 2, 2, 2]

def test_dutch_national_flag_sort_boundary_case_mixed_start():
    """Test case to ensure correct sorting when the sequence starts with 2s."""
    # FIX: This tests the boundary condition where the initial elements are the largest value (2).
    assert dutch_national_flag_sort([2, 2, 0, 1]) == [0, 1, 2, 2]

def test_dutch_national_flag_sort_boundary_case_mixed_end():
    """Test case to ensure correct sorting when the sequence ends with 0s."""
    # FIX: This tests the boundary condition where the initial elements are the smallest value (0).
    assert dutch_national_flag_sort([0, 0, 1, 0]) == [0, 0, 0, 1]