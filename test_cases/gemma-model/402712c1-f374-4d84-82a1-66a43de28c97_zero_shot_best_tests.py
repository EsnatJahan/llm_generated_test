import pytest
from source_module import get_index_of_rightmost_set_bit

def test_get_index_of_rightmost_set_bit_zero():
    """Test case for input 0, which should return 0 based on doctest."""
    assert get_index_of_rightmost_set_bit(0) == 0

def test_get_index_of_rightmost_set_bit_power_of_two():
    """Test case for a power of two (8 = 1000_2), expecting index 3."""
    # 8 in binary is 1000. Rightmost set bit is at index 3 (0-indexed).
    assert get_index_of_rightmost_set_bit(8) == 3

def test_get_index_of_rightmost_set_bit_non_power_of_two_small():
    """Test case for a small number (5 = 101_2), expecting index 0."""
    # 5 in binary is 101. Rightmost set bit is at index 0.
    assert get_index_of_rightmost_set_bit(5) == 0

def test_get_index_of_rightmost_set_bit_non_power_of_two_medium():
    """Test case for a medium number (36 = 100100_2), expecting index 2."""
    # 36 in binary is 100100. Rightmost set bit is at index 2.
    assert get_index_of_rightmost_set_bit(36) == 2

def test_get_index_of_rightmost_set_bit_number_with_trailing_zeros():
    """Test case for a number ending in zeros (12 = 1100_2), expecting index 2."""
    # 12 in binary is 1100. Rightmost set bit is at index 2.
    assert get_index_of_rightmost_set_bit(12) == 2

def test_get_index_of_rightmost_set_bit_large_number():
    """Test case for a larger number (1024 = 2^10), expecting index 10."""
    # 1024 is 2^10.
    assert get_index_of_rightmost_set_bit(1024) == 10

def test_get_index_of_rightmost_set_bit_one():
    """Test case for the number 1 (0001_2), expecting index 0."""
    assert get_index_of_rightmost_set_bit(1) == 0

def test_get_index_of_rightmost_set_bit_negative_input_raises_value_error():
    """Test that a negative integer input raises a ValueError."""
    with pytest.raises(ValueError, match="Input must be a non-negative integer"):
        get_index_of_rightmost_set_bit(-18)

def test_get_index_of_rightmost_set_bit_non_integer_input_raises_value_error():
    """Test that a string input raises a ValueError."""
    with pytest.raises(ValueError, match="Input must be a non-negative integer"):
        get_index_of_rightmost_set_bit('test')

def test_get_index_of_rightmost_set_bit_float_input_raises_value_error():
    """Test that a float input raises a ValueError."""
    with pytest.raises(ValueError, match="Input must be a non-negative integer"):
        get_index_of_rightmost_set_bit(1.25)