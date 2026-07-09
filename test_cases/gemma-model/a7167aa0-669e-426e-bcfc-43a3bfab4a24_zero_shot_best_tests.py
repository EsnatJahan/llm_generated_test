import pytest
from source_module import binary_coded_decimal

def test_binary_coded_decimal_negative_numbers():
    """Test binary_coded_decimal with negative inputs based on doctests."""
    # Based on doctests: binary_coded_decimal(-2) -> '0b0000', binary_coded_decimal(-1) -> '0b0000'
    assert binary_coded_decimal(-2) == '0b0000'
    assert binary_coded_decimal(-1) == '0b0000'

def test_binary_coded_decimal_zero():
    """Test binary_coded_decimal with zero."""
    # Based on doctests: binary_coded_decimal(0) -> '0b0000'
    assert binary_coded_decimal(0) == '0b0000'

def test_binary_coded_decimal_single_digit():
    """Test binary_coded_decimal for single digits (3 and 2)."""
    # Based on doctests: binary_coded_decimal(3) -> '0b0011', binary_coded_decimal(2) -> '0b0010'
    assert binary_coded_decimal(3) == '0b0011'
    assert binary_coded_decimal(2) == '0b0010'

def test_binary_coded_decimal_multi_digit_small():
    """Test binary_coded_decimal for a multi-digit number (12)."""
    # Based on doctests: binary_coded_decimal(12) -> '0b00010010'
    assert binary_coded_decimal(12) == '0b00010010'

def test_binary_coded_decimal_multi_digit_large():
    """Test binary_coded_decimal for a larger number (987)."""
    # Based on doctests: binary_coded_decimal(987) -> '0b100110000111'
    assert binary_coded_decimal(987) == '0b100110000111'

def test_binary_coded_decimal_boundary_case_max_value():
    """Test a number that results in a specific binary representation (e.g., 15)."""
    # 15 in binary is 1111. Expected: '0b1111'
    assert binary_coded_decimal(15) == '0b1111'

def test_binary_coded_decimal_boundary_case_power_of_two_minus_one():
    """Test a number just below a power of two (e.g., 7)."""
    # 7 in binary is 111. Expected: '0b0111'
    assert binary_coded_decimal(7) == '0b0111'

def test_binary_coded_decimal_boundary_case_power_of_two():
    """Test a power of two (e.g., 8)."""
    # 8 in binary is 1000. Expected: '0b1000'
    assert binary_coded_decimal(8) == '0b1000'

def test_binary_coded_decimal_large_number():
    """Test a larger number to ensure correct string joining and padding."""
    # 255 (FF in hex) -> 1111 1111. Expected: '0b11111111'
    assert binary_coded_decimal(255) == '0b11111111'

def test_binary_coded_decimal_large_number_with_padding():
    """Test a number that requires multiple digits and padding (e.g., 1024)."""
    # 1024 in binary is 10000000000 (11 bits). Digits: 1, 0, 2, 4
    # 1 -> 0001, 0 -> 0000, 2 -> 0010, 4 -> 0100
    # Expected: '0b0001000000100100'