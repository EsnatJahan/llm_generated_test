import pytest
from source_module import minimum_squares_to_represent_a_number
import math
import sys

def test_minimum_squares_to_represent_a_number_known_values():
    """Test known correct values provided in the documentation."""
    assert minimum_squares_to_represent_a_number(25) == 1
    assert minimum_squares_to_represent_a_number(37) == 2
    assert minimum_squares_to_represent_a_number(21) == 3
    assert minimum_squares_to_represent_a_number(58) == 2
    assert minimum_squares_to_represent_a_number(0) == 1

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

def test_minimum_squares_to_represent_a_number_large_perfect_square():
    """Test a case where the number is a perfect square (e.g., 16)."""
    # 16 = 4^2. Should be 1 square.
    assert minimum_squares_to_represent_a_number(16) == 1

def test_minimum_squares_to_represent_a_number_one():
    """Test the smallest positive natural number (1)."""
    # 1 = 1^2. Should be 1 square.
    assert minimum_squares_to_represent_a_number(1) == 1

def test_minimum_squares_to_represent_a_number_small_non_square():
    """Test a small number that is not a perfect square (e.g., 2)."""
    # 2 = 1^2 + 1^2. Should be 2 squares (1^2 and 1^2).
    # Based on the logic: answers[2] = min(1 + answers[2-1^2=1], 1 + answers[2-1^2=1])
    # answers[1] = 1 (since 1 = 1^2)
    # answers[2] = min(1 + answers[1], 1 + answers[1]) = min(1+1, 1+1) = 2
    assert minimum_squares_to_represent_a_number(2) == 2

def test_minimum_squares_to_represent_a_number_three():
    """Test a number that requires multiple squares (e.g., 3)."""
    # 3 = 1^2 + 1^2 + 1^2. Should be 3 squares.
    # answers[3] = min(1 + answers[2], 1 + answers[2]) = min(1+2, 1+2) = 3
    assert minimum_squares_to_represent_a_number(3) == 3

def test_minimum_squares_to_represent_a_number_four():
    """Test a perfect square that is a composite square (e.g., 4)."""
    # 4 = 2^2. Should be 1 square.
    assert minimum_squares_to_represent_a_number(4) == 1

def test_minimum_squares_to_represent_a_number_five():
    """Test a number requiring multiple squares (e.g., 5)."""
    # 5 = 2^2 + 1^2. Should be 2 squares.
    # answers[5] = min(1 + answers[5-1^2=4], 1 + answers[5-2^2=1