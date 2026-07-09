import pytest
from source_module import get_index_of_rightmost_set_bit

def test_get_index_of_rightmost_set_bit_zero():
    """Test case for input 0, which should return 0 according to doctest."""
    assert get_index_of_rightmost_set_bit(0) == 0

def test_get_index_of_rightmost_set_bit_power_of_two():
    """Test case for a power of two (8 = 1000_2), expecting index 3."""
    assert get_index_of_rightmost_set_bit(8) == 3

def test_get_index_of_rightmost_set_bit_general_case_5():
    """Test case for number 5 (101_2), expecting index 0."""
    assert get_index_of_rightmost_set_bit(5) == 0

def test_get_index_of_rightmost_set_bit_general_case_36():
    """Test case for number 36 (100100_2), expecting index 2."""
    assert get_index_of_rightmost_set_bit(36) == 2

def test_get_index_of_rightmost_set_bit_large_number():
    """Test case for a larger number, e.g., 17 (10001_2), expecting index 0."""
    assert get_index_of_rightmost_set_bit(17) == 0

def test_get_index_of_rightmost_set_bit_large_number_with_bit_at_end():
    """Test case for a number ending in a set bit, e.g., 12 (1100_2), expecting index 2."""
    assert get_index_of_rightmost_set_bit(12) == 2

def test_get_index_of_rightmost_set_bit_one():
    """Test case for the smallest positive integer, 1 (1_2), expecting index 0."""
    assert get_index_of_rightmost_set_bit(1) == 0

def test_get_index_of_rightmost_set_bit_negative_input():
    """Test that a negative integer raises a ValueError."""
    with pytest.raises(ValueError, match="Input must be a non-negative integer"):
        get_index_of_rightmost_set_bit(-18)

def test_get_index_of_rightmost_set_bit_non_integer_input():
    """Test that a non-integer input (string) raises a ValueError."""
    with pytest.raises(ValueError, match="Input must be a non-negative integer"):
        get_index_of_rightmost_set_bit('test')

def test_get_index_of_rightmost_set_bit_float_input():
    """Test that a float input raises a ValueError."""
    with pytest.raises(ValueError, match="Input must be a non-negative integer"):
        get_index_of_rightmost_set_bit(1.25)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import get_index_of_rightmost_set_bit

def test_get_index_of_rightmost_set_bit_zero():
    """
    Test case for input 0, which should return 0 according to doctest.
    """
    assert get_index_of_rightmost_set_bit(0) == 0

def test_get_index_of_rightmost_set_bit_positive_numbers():
    """
    Test case for a general positive number (5 = 101_2). The rightmost set bit is at index 0.
    """
    assert get_index_of_rightmost_set_bit(5) == 0

def test_get_index_of_rightmost_set_bit_power_of_two():
    """
    Test case for a power of two (8 = 1000_2). The rightmost set bit is at index 3.
    """
    assert get_index_of_rightmost_set_bit(8) == 3

def test_get_index_of_rightmost_set_bit_general_case_36():
    """
    Test case for 36 (100100_2). The rightmost set bit is at index 2.
    (36 = 32 + 4).
    """
    assert get_index_of_rightmost_set_bit(36) == 2

def test_get_index_of_rightmost_set_bit_large_number():
    """
    Test case for a larger number to ensure the loop logic works correctly.
    Test with 10 (1010_2). Rightmost set bit is at index 1.
    """
    assert get_index_of_rightmost_set_bit(10) == 1

def test_get_index_of_rightmost_set_bit_large_number_with_bit_at_end():
    """
    Test case for a number where the rightmost set bit is the least significant bit (1).
    Test with 1 (0001_2). Rightmost set bit is at index 0.
    """
    assert get_index_of_rightmost_set_bit(1) == 0

def test_get_index_of_rightmost_set_bit_max_int_value():
    """
    Test case for the largest possible positive integer that fits in a standard 32-bit signed int
    (or just a large number to test bit shifting limits).
    Test with 2**31 - 1 (all bits set up to 30). Rightmost set bit is at index 0.
    """
    max_val = (1 << 31) - 1
    assert get_index_of_rightmost_set_bit(max_val) == 0

def test_get_index_of_rightmost_set_bit_boundary_case_just_above_power_of_two():
    """
    Test case for a number just above a power of two (e.g., 9 = 1001_2). Rightmost set bit is at index 0.
    """
    assert get_index_of_rightmost_set_bit(9) == 0

def test_get_index_of_rightmost_set_bit_negative_input_raises_value_error():
    """
    Test case to ensure a negative integer raises a ValueError as specified in doctests.
    """
    with pytest.raises(ValueError, match="Input must be a non-negative integer"):
        get_index_of_rightmost_set_bit(-18)

def test_get_index_of_rightmost_set_bit_non_integer_input_raises_value_error():
    """
    Test case to ensure non-integer inputs (string) raise a ValueError as specified in doctests.
    """
    with pytest.raises(ValueError, match="Input must be a non-negative integer"):
        get_index_of_rightmost_set_bit('test')

def test_get_index_of_rightmost_set_bit_float_input_raises_value_error():
    """
    Test case to ensure float inputs raise a ValueError as specified in doctests.
    """