import pytest
import math
import sys
from source_module import minimum_squares_to_represent_a_number

def test_minimum_squares_to_represent_a_number_known_values():
    """Test known correct values provided in the documentation."""
    assert minimum_squares_to_represent_a_number(25) == 1
    assert minimum_squares_to_represent_a_number(37) == 2
    assert minimum_squares_to_represent_a_number(21) == 3
    assert minimum_squares_to_represent_a_number(58) == 2

def test_minimum_squares_to_represent_a_number_zero_edge_case():
    """Test the edge case where the input is 0, which should return 1."""
    assert minimum_squares_to_represent_a_number(0) == 1

def test_minimum_squares_to_represent_a_number_one():
    """Test the case for input 1 (1 = 1^2, so 1 square)."""
    # Based on the DP logic: answers[1] = min(1 + answers[1-1^2]) = min(1 + answers[0]) = 1 + 0 = 1
    assert minimum_squares_to_represent_a_number(1) == 1

def test_minimum_squares_to_represent_a_number_small_number():
    """Test a small number (e.g., 4 = 2^2, should be 1 square)."""
    # 4 = 2^2. Should be 1.
    assert minimum_squares_to_represent_a_number(4) == 1

def test_minimum_squares_to_represent_a_number_number_requiring_multiple_squares():
    """Test a number that requires multiple squares (e.g., 5 = 2^2 + 1, so 2 squares)."""
    # 5 = 2^2 + 1^2. Should be 2.
    assert minimum_squares_to_represent_a_number(5) == 2

def test_minimum_squares_to_represent_a_number_large_number():
    """Test a slightly larger number to ensure the DP calculation holds."""
    # 13 = 3^2 + 2^2 = 9 + 4. Should be 2.
    assert minimum_squares_to_represent_a_number(13) == 2

def test_minimum_squares_to_represent_a_number_negative_input():
    """Test that a negative number raises a ValueError."""
    with pytest.raises(ValueError, match="the value of input must not be a negative number"):
        minimum_squares_to_represent_a_number(-1)
    with pytest.raises(ValueError, match="the value of input must not be a negative number"):
        minimum_squares_to_represent_a_number(-10)

def test_minimum_squares_to_represent_a_number_non_integer_input():
    """Test that a non-integer input raises a ValueError."""
    with pytest.raises(ValueError, match="the value of input must be a natural number"):
        minimum_squares_to_represent_a_number(12.34)
    with pytest.raises(ValueError, match="the value of input must be a natural number"):
        minimum_squares_to_represent_a_number(1.5)