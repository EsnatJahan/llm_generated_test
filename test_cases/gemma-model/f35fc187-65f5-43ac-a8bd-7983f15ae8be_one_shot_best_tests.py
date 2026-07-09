import pytest
from source_module import hexagonal_numbers

def test_hexagonal_numbers_standard_case_10():
    """Tests hexagonal_numbers with a length of 10, checking against known values."""
    expected = [0, 1, 6, 15, 28, 45, 66, 91, 120, 153]
    assert hexagonal_numbers(10) == expected

def test_hexagonal_numbers_standard_case_5():
    """Tests hexagonal_numbers with a length of 5, checking against known values."""
    expected = [0, 1, 6, 15, 28]
    assert hexagonal_numbers(5) == expected

def test_hexagonal_numbers_edge_case_length_zero():
    """Tests that hexagonal_numbers raises ValueError when length is 0."""
    with pytest.raises(ValueError, match="Length must be a positive integer."):
        hexagonal_numbers(0)

def test_hexagonal_numbers_edge_case_negative_length():
    """Tests that hexagonal_numbers raises ValueError when length is negative."""
    with pytest.raises(ValueError, match="Length must be a positive integer."):
        hexagonal_numbers(-5)

def test_hexagonal_numbers_edge_case_non_integer_float():
    """Tests that hexagonal_numbers raises ValueError when length is a float."""
    with pytest.raises(ValueError, match="Length must be a positive integer."):
        hexagonal_numbers(5.5)

def test_hexagonal_numbers_edge_case_non_integer_string():
    """Tests that hexagonal_numbers raises ValueError when length is a string."""
    with pytest.raises(ValueError, match="Length must be a positive integer."):
        hexagonal_numbers("5")

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import hexagonal_numbers

def test_hexagonal_numbers_doc_test_10():
    """
    Test case derived directly from the docstring example for length 10.
    This ensures the core logic matches the documented expected output.
    """
    expected = [0, 1, 6, 15, 28, 45, 66, 91, 120, 153]
    assert hexagonal_numbers(10) == expected

def test_hexagonal_numbers_doc_test_5():
    """
    Test case derived directly from the docstring example for length 5.
    This ensures the core logic matches the documented expected output.
    """
    expected = [0, 1, 6, 15, 28]
    assert hexagonal_numbers(5) == expected

def test_hexagonal_numbers_edge_case_zero_raises_value_error():
    """
    Test case derived from the docstring example for length 0, which should raise a ValueError.
    This verifies the boundary condition check for length <= 0.
    """
    with pytest.raises(ValueError, match="Length must be a positive integer."):
        hexagonal_numbers(0)

def test_hexagonal_numbers_edge_case_negative_length_raises_value_error():
    """
    Test case to ensure a negative integer input correctly raises a ValueError.
    This covers the negative boundary condition.
    """
    with pytest.raises(ValueError, match="Length must be a positive integer."):
        hexagonal_numbers(-5)

def test_hexagonal_numbers_edge_case_non_integer_float_raises_value_error():
    """
    Test case to ensure a float input correctly raises a ValueError, as the type check is explicit.
    This verifies the isinstance check.
    """
    with pytest.raises(ValueError, match="Length must be a positive integer."):
        hexagonal_numbers(5.5)

def test_hexagonal_numbers_edge_case_non_integer_string_raises_value_error():
    """
    Test case to ensure a string input correctly raises a ValueError, as the type check is explicit.
    This verifies the isinstance check for non-int types.
    """
    with pytest.raises(ValueError, match="Length must be a positive integer."):
        hexagonal_numbers("a")

def test_hexagonal_numbers_boundary_case_length_one():
    """
    Test case for the smallest valid positive integer input (length = 1).
    h_1 = 1 * (2*1 - 1) = 1. The result should be [0].
    """
    expected = [0]
    assert hexagonal_numbers(1) == expected

def test_hexagonal_numbers_boundary_case_length_two():
    """
    Test case for the next smallest valid input (length = 2).
    h_1 = 0, h_2 = 2*(2*2 - 1) = 2 * 3 = 6. The result should be [0, 6].
    """
    expected = [0, 6]
    assert hexagonal_numbers(2) == expected

def test_hexagonal_numbers_large_input():
    """
    Test case to check performance and correctness for a moderately large input (e.g., length 15).
    This ensures the list comprehension handles larger ranges correctly.
    """
    # Calculation check: h_14 = 14 * (2*14 - 1) = 14 * 27 = 378
    # h_15 = 15 * (2*15 - 1) = 15 * 29 = 435
    expected = [n * (2 * n - 1) for n in range(15)]
    assert hexagonal_numbers(15) == expected