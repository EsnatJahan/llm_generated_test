import pytest
from source_module import excess_3_code

def test_excess_3_code_zero():
    """Test the excess-3 code for input 0, based on doctest."""
    expected = '0b0011'
    assert excess_3_code(0) == expected

def test_excess_3_code_three():
    """Test the excess-3 code for input 3, based on doctest."""
    expected = '0b0110'
    assert excess_3_code(3) == expected

def test_excess_3_code_two():
    """Test the excess-3 code for input 2, based on doctest."""
    expected = '0b0101'
    assert excess_3_code(2) == expected

def test_excess_3_code_twenty():
    """Test the excess-3 code for input 20, based on doctest."""
    expected = '0b01010011'
    assert excess_3_code(20) == expected

def test_excess_3_code_one_hundred_twenty():
    """Test the excess-3 code for input 120, based on doctest."""
    expected = '0b010001010011'
    assert excess_3_code(120) == expected

def test_excess_3_code_single_digit_zero():
    """Test the excess-3 code for a single digit 0."""
    # 0 -> 3 (binary 11) -> padded to 4 bits: 0011
    expected = '0b0011'
    assert excess_3_code(0) == expected

def test_excess_3_code_single_digit_nine():
    """Test the excess-3 code for a single digit 9."""
    # 9 + 3 = 12. bin(12) = 0b1100. Padded to 4 bits: 1100
    expected = '0b1100'
    assert excess_3_code(9) == expected

def test_excess_3_code_single_digit_eight():
    """Test the excess-3 code for a single digit 8."""
    # 8 + 3 = 11. bin(11) = 0b1011. Padded to 4 bits: 1011
    expected = '0b1011'
    assert excess_3_code(8) == expected

def test_excess_3_code_boundary_one():
    """Test the excess-3 code for input 1."""
    # 1 + 3 = 4. bin(4) = 0b100. Padded to 4 bits: 0100
    expected = '0b0100'
    assert excess_3_code(1) == expected

def test_excess_3_code_boundary_seven():
    """Test the excess-3 code for input 7."""
    # 7 + 3 = 10. bin(10) = 0b1010. Padded to 4 bits: 1010
    expected = '0b1010'
    assert excess_3_code(7) == expected

def test_excess_3_code_multi_digit_small():
    """Test the excess-3 code for a small multi-digit number (e.g., 11)."""
    # Digits: 1, 1
    # 1 + 3 = 4 -> 0100
    # 1 + 3 = 4 -> 0100
    expected = '0b01000100'
    assert excess_3_code(11) == expected

def test_excess_3_code_multi_digit_large():
    """Test the excess-3 code for a larger number (e.g., 123)."""
    # Digits: 1, 2, 3
    # 1 + 3 = 4 -> 0100
    # 2 + 3 = 5 -> 0101
    # 3 + 3 = 6 -> 0110
    expected = '0b010001010110'
    assert excess_3_code