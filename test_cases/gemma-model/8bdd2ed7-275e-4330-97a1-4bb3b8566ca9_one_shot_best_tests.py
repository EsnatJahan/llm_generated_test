from math import log2
import pytest
from source_module import binary_count_trailing_zeros

def test_binary_count_trailing_zeros_known_values():
    """Test the function with values provided in the documentation."""
    assert binary_count_trailing_zeros(25) == 0
    assert binary_count_trailing_zeros(36) == 2
    assert binary_count_trailing_zeros(16) == 4
    assert binary_count_trailing_zeros(58) == 1
    assert binary_count_trailing_zeros(4294967296) == 32
    assert binary_count_trailing_zeros(0) == 0

def test_binary_count_trailing_zeros_positive_powers_of_two():
    """Test powers of two, which should have a high number of trailing zeros."""
    # 16 is 2^4, should have 4 trailing zeros
    assert binary_count_trailing_zeros(16) == 4
    # 4294967296 is 2^32, should have 32 trailing zeros
    assert binary_count_trailing_zeros(4294967296) == 32

def test_binary_count_trailing_zeros_non_powers_of_two():
    """Test numbers that are not powers of two."""
    # 25 in binary is 11001 (LSB is 1, so 0 trailing zeros)
    assert binary_count_trailing_zeros(25) == 0
    # 36 in binary is 100100 (LSB is 00, so 2 trailing zeros)
    assert binary_count_trailing_zeros(36) == 2
    # 58 in binary is 111010 (LSB is 0, so 1 trailing zero)
    assert binary_count_trailing_zeros(58) == 1

def test_binary_count_trailing_zeros_edge_case_zero():
    """Test the edge case where the input is 0."""
    assert binary_count_trailing_zeros(0) == 0

def test_binary_count_trailing_zeros_negative_input_raises_value_error():
    """Test that a negative integer raises a ValueError."""
    with pytest.raises(ValueError, match="Input value must be a positive integer"):
        binary_count_trailing_zeros(-10)

def test_binary_count_trailing_zeros_float_input_raises_type_error():
    """Test that a float input raises a TypeError."""
    with pytest.raises(TypeError, match="Input value must be a 'int' type"):
        binary_count_trailing_zeros(0.8)

def test_binary_count_trailing_zeros_string_input_raises_type_error():
    """Test that a string input raises a TypeError."""
    with pytest.raises(TypeError, match="Input value must be a 'int' type"):
        binary_count_trailing_zeros("0")