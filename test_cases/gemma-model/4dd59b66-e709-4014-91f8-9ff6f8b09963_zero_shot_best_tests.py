import pytest
from source_module import roman_to_int

def test_roman_to_int_basic_cases():
    """Test conversion for basic Roman numerals."""
    assert roman_to_int("III") == 3
    assert roman_to_int("IV") == 4
    assert roman_to_int("IX") == 9
    assert roman_to_int("LVIII") == 58
    assert roman_to_int("MCMXCIV") == 1994

def test_roman_to_int_subtractive_cases():
    """Test conversion involving subtractive notation (IV, IX, XL, XC, CD, CM)."""
    assert roman_to_int("IV") == 4
    assert roman_to_int("IX") == 9
    assert roman_to_int("XL") == 40
    assert roman_to_int("XC") == 90
    assert roman_to_int("CD") == 400
    assert roman_to_int("CM") == 900

def test_roman_to_int_large_values():
    """Test conversion for larger values up to 3999."""
    assert roman_to_int("MMMCMXCIX") == 3999
    assert roman_to_int("MMMDCCCLXXXVIII") == 3888

def test_roman_to_int_single_character():
    """Test conversion for single character Roman numerals."""
    assert roman_to_int("I") == 1
    assert roman_to_int("V") == 5
    assert roman_to_int("X") == 10
    assert roman_to_int("L") == 50
    assert roman_to_int("C") == 100
    assert roman_to_int("D") == 500
    assert roman_to_int("M") == 1000

def test_roman_to_int_mixed_cases():
    """Test conversion with a mix of additive and subtractive rules."""
    # Example: VI = 5 + 1 = 6
    assert roman_to_int("VI") == 6
    # Example: LXIV = 50 + (5 - 1) = 54
    assert roman_to_int("LXIV") == 64
    # Example: MCM = 1000 + 900 = 1900
    assert roman_to_int("MCM") == 1900

def test_roman_to_int_edge_case_boundary():
    """Test boundary conditions near the maximum allowed value (3999)."""
    assert roman_to_int("MMMCMXCIX") == 3999
    assert roman_to_int("MMMCMXCIV") == 3994