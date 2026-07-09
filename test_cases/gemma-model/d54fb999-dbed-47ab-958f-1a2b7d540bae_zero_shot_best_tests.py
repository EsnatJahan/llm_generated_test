import pytest
from unittest.mock import patch
from source_module import hamming

def test_hamming_raises_value_error_for_non_positive_input():
    """
    Test case to ensure hamming raises a ValueError when n_element is less than 1,
    as specified by the docstring example hamming(-5).
    """
    with pytest.raises(ValueError, match="n_element should be a positive number"):
        hamming(-5)
    with pytest.raises(ValueError, match="n_element should be a positive number"):
        hamming(0)

def test_hamming_returns_correct_list_for_n_equals_1():
    """
    Test case for the boundary condition where n_element is 1.
    The expected result is [1].
    """
    expected = [1]
    assert hamming(1) == expected

def test_hamming_returns_correct_list_for_n_equals_5():
    """
    Test case verifying the result for n_element = 5, based on the provided doctest.
    Expected: [1, 2, 3, 4, 5]
    """
    expected = [1, 2, 3, 4, 5]
    assert hamming(5) == expected

def test_hamming_returns_correct_list_for_n_equals_10():
    """
    Test case verifying the result for n_element = 10, based on the provided doctest.
    Expected: [1, 2, 3, 4, 5, 6, 8, 9, 10, 12]
    """
    expected = [1, 2, 3, 4, 5, 6, 8, 9, 10, 12]
    assert hamming(10) == expected

def test_hamming_returns_correct_list_for_n_equals_15():
    """
    Test case verifying the result for n_element = 15, based on the provided doctest.
    Expected: [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24]
    """
    expected = [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24]
    assert hamming(15) == expected

def test_hamming_boundary_case_n_equals_1():
    """
    Test case explicitly checking the smallest valid input, n_element = 1.
    This ensures the initialization and loop condition (index < n_element) handles the base case correctly.
    """
    expected = [1]
    assert hamming(1) == expected

def test_hamming_input_type_handling_integer():
    """
    Test case to ensure the function correctly handles standard integer input.
    This verifies the explicit cast `n_element = int(n_element)` works as expected.
    """
    expected = [1, 2, 3, 4, 5]
    assert hamming(5) == expected

def test_hamming_input_type_handling_float_input():
    """
    Test case to ensure the function correctly handles float input by casting it to an integer.
    If input is 5.9, it should behave like hamming(5).
    """
    # Tracing: n_element = float(5.9) -> int(5.9) -> 5.
    expected = [1, 2, 3, 4, 5]
    assert hamming(5.9) == expected

def test_hamming_large_input_stress_test():
    """
    Test case to check performance and correctness for a moderately larger input (e.g., n=20).
    This tests the iterative logic for generating subsequent Hamming numbers.
    """
    # Based on sequence generation logic, we calculate the expected result for n=20.
    # Sequence continues: ..., 24, 30, 36, 40, 45, 48, 50, 54, 60, ...
    # The 20th element (index 19) should be calculated.
    # For n=15, the