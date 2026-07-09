import pytest
from source_module import excess_3_code

def test_excess_3_code_zero():
    """Test the excess-3 code for input 0, based on doctest."""
    assert excess_3_code(0) == '0b0011'

def test_excess_3_code_three():
    """Test the excess-3 code for input 3, based on doctest."""
    assert excess_3_code(3) == '0b0110'

def test_excess_3_code_two():
    """Test the excess-3 code for input 2, based on doctest."""
    assert excess_3_code(2) == '0b0101'

def test_excess_3_code_twenty():
    """Test the excess-3 code for input 20, based on doctest."""
    assert excess_3_code(20) == '0b01010011'

def test_excess_3_code_one_hundred_twenty():
    """Test the excess-3 code for input 120, based on doctest."""
    assert excess_3_code(120) == '0b010001010011'

def test_excess_3_code_single_digit_zero():
    """Test the excess-3 code for a single digit 0."""
    # 0 -> digit '0'. 0 + 3 = 3. bin(3) = '0b11'. zfill(4) = '0011'. Result: '0b0011'
    assert excess_3_code(0) == '0b0011'

def test_excess_3_code_single_digit_nine():
    """Test the excess-3 code for a single digit 9."""
    # 9 -> digit '9'. 9 + 3 = 12. bin(12) = '0b1100'. zfill(4) = '1100'. Result: '0b1100'
    assert excess_3_code(9) == '0b1100'

def test_excess_3_code_boundary_zero_to_one():
    """Test the boundary case from 0 to 1."""
    # 1 -> digit '1'. 1 + 3 = 4. bin(4) = '0b100'. zfill(4) = '0100'. Result: '0b0100'
    assert excess_3_code(1) == '0b0100'

def test_excess_3_code_boundary_to_three():
    """Test the boundary case from 2 to 3 (just before a carry/change in structure)."""
    # 2 -> '0b0101'
    # 3 -> '0b0110'
    assert excess_3_code(2) == '0b0101'
    assert excess_3_code(3) == '0b0110'

def test_excess_3_code_large_number():
    """Test the excess-3 code for a larger number (e.g., 999)."""
    # 999:
    # 9+3=12 (1100)
    # 9+3=12 (1100)
    # 9+3=12 (1100)
    # Result: '0b110011001100'
    assert excess_3_code(999) == '0b110011001100'

def test_excess_3_code_number_with_zero_digits():
    """Test the excess-3 code for a number containing zeros (e.g., 102)."""
    # 102:
    # 1 -> 4 (0100)
    # 0 -> 3 (0011)
    # 2 -> 5 (0101)
    # Result: '0b010000110101'
    assert excess_3_code(102) == '0b010000110101'