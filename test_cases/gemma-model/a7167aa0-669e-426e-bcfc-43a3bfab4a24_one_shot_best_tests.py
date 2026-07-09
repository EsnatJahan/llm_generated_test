import pytest
from source_module import binary_coded_decimal

def test_binary_coded_decimal_negative_two():
    """Test case for binary_coded_decimal(-2) based on documentation."""
    assert binary_coded_decimal(-2) == '0b0000'

def test_binary_coded_decimal_negative_one():
    """Test case for binary_coded_decimal(-1) based on documentation."""
    assert binary_coded_decimal(-1) == '0b0000'

def test_binary_coded_decimal_zero():
    """Test case for binary_coded_decimal(0) based on documentation."""
    assert binary_coded_decimal(0) == '0b0000'

def test_binary_coded_decimal_three():
    """Test case for binary_coded_decimal(3) based on documentation."""
    assert binary_coded_decimal(3) == '0b0011'

def test_binary_coded_decimal_two():
    """Test case for binary_coded_decimal(2) based on documentation."""
    assert binary_coded_decimal(2) == '0b0010'

def test_binary_coded_decimal_twelve():
    """Test case for binary_coded_decimal(12) based on documentation."""
    assert binary_coded_decimal(12) == '0b00010010'

def test_binary_coded_decimal_large_number():
    """Test case for binary_coded_decimal(987) based on documentation."""
    assert binary_coded_decimal(987) == '0b100110000111'

def test_binary_coded_decimal_single_digit():
    """Test case for a single digit input (e.g., 5)."""
    # 5 in binary is 101. Padded to 4 bits is 0101.
    assert binary_coded_decimal(5) == '0b0101'

def test_binary_coded_decimal_boundary_case_max_4bit():
    """Test case for a number that results in a 4-bit representation (e.g., 15)."""
    # 15 in binary is 1111.
    assert binary_coded_decimal(15) == '0b1111'

def test_binary_coded_decimal_number_requiring_padding():
    """Test case for a number requiring padding (e.g., 10)."""
    # 10 is 1010.
    assert binary_coded_decimal(10) == '0b1010'

def test_binary_coded_decimal_number_requiring_multiple_digits():
    """Test case for a multi-digit number (e.g., 25)."""
    # 25 = 16 + 8 + 1 = 11001. Digits are 2, 5.
    # 2 -> 0010, 5 -> 0101
    assert binary_coded_decimal(25) == '0b00100101'

def test_binary_coded_decimal_large_number_with_zero_digits():
    """Test case for a large number containing zero digits (e.g., 1000)."""
    # 1000 = 1111101000. Digits: 1, 0, 0, 0
    # 1 -> 0001, 0 -> 0000
    assert binary_coded_decimal(1000) == '0b000100000000'

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import binary_coded_decimal

def test_binary_coded_decimal_negative_two():
    """Test case for the documented example: binary_coded_decimal(-2) should be '0b0000'."""
    # FIX: This test is likely passing based on the previous status, but we verify the logic for negative numbers.
    assert binary_coded_decimal(-2) == '0b0000'

def test_binary_coded_decimal_negative_one():
    """Test case for the documented example: binary_coded_decimal(-1) should be '0b0000'."""
    # FIX: Verifying the logic for -1 based on documentation.
    assert binary_coded_decimal(-1) == '0b0000'

def test_binary_coded_decimal_zero():
    """Test case for the documented example: binary_coded_decimal(0) should be '0b0000'."""
    # FIX: Verifying the logic for 0 based on documentation.
    assert binary_coded_decimal(0) == '0b0000'

def test_binary_coded_decimal_three():
    """Test case for the documented example: binary_coded_decimal(3) should be '0b0011'."""
    # FIX: Verifying the logic for 3 based on documentation.
    assert binary_coded_decimal(3) == '0b0011'

def test_binary_coded_decimal_two():
    """Test case for the documented example: binary_coded_decimal(2) should be '0b0010'."""
    # FIX: Verifying the logic for 2 based on documentation.
    assert binary_coded_decimal(2) == '0b0010'

def test_binary_coded_decimal_twelve():
    """Test case for the documented example: binary_coded_decimal(12) should be '0b00010010'."""
    # FIX: Verifying the logic for 12 based on documentation.
    assert binary_coded_decimal(12) == '0b00010010'

def test_binary_coded_decimal_large_number():
    """Test case for the documented example: binary_coded_decimal(987) should be '0b100110000111'."""
    # FIX: Verifying the logic for 987 based on documentation.
    assert binary_coded_decimal(987) == '0b100110000111'

# FIX: Test case for an edge case: a number that results in a single digit (e.g., 7)
def test_binary_coded_decimal_single_digit():
    """Test case for a single digit input (7) to ensure correct 4-bit padding."""
    # FIX: Testing a standard digit not explicitly in the docstrings to ensure padding works correctly.
    # 7 in binary is 111. Padded to 4 bits is 0111.
    assert binary_coded_decimal(7) == '0b0111'

# FIX: Test case for the boundary condition where the number is slightly less than a power of 10 (e.g., 999)
def test_binary_coded_decimal_boundary_high():
    """Test case for a large number near a boundary (999) to check multi-digit processing."""
    # FIX: Testing 999. Digits are '9', '9', '9'. 9 is 1001.
    # Expected: '0b1001100110011001'
    assert binary_coded_decimal(999) == '0b1001100110011001'

# FIX: Test case for the boundary condition where the number is slightly more than a power of 10 (e.g., 1000)
def test_binary_coded_decimal_boundary_low():
    """Test case for a number that is a power of 10 (1000) to check digit separation."""
    # FIX: Testing 1000. Digits are '1', '0', '0', '0'.
    # 1 -> 0001, 0 -> 000