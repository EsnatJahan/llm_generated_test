import pytest
from source_module import roman_to_int


def test_roman_to_int_basic_cases():
    """Test conversion for simple, standard Roman numerals."""
    assert roman_to_int("III") == 3
    assert roman_to_int("IV") == 4
    assert roman_to_int("IX") == 9
    assert roman_to_int("LVIII") == 58  # L=50, V=5, III=3 -> 58
    assert roman_to_int("MCMXCIV") == 1994  # M=1000, CM=900, XC=90, IV=4 -> 1994

def test_roman_to_int_boundary_conditions():
    """Test conversion for boundary values (1 and 3999)."""
    # Minimum valid input
    assert roman_to_int("I") == 1
    # Maximum valid input
    assert roman_to_int("MMMCMXCIX") == 3999

def test_roman_to_int_subtractive_cases():
    """Test cases involving subtractive notation (IV, IX, XL, XC, CD, CM)."""
    assert roman_to_int("XL") == 40
    assert roman_to_int("XC") == 90
    assert roman_to_int("CD") == 400
    assert roman_to_int("CM") == 900

def test_roman_to_int_mixed_cases():
    """Test conversion for mixed additive and subtractive notations."""
    # Example: MMXXIII = 2023
    assert roman_to_int("MMXXIII") == 2023
    # Example: MDCLXVI = 1666
    assert roman_to_int("MDCLXVI") == 1666
    # Example: XIV = 14
    assert roman_to_int("XIV") == 14

def test_roman_to_int_single_character():
    """Test conversion for single character Roman numerals."""
    assert roman_to_int("V") == 5
    assert roman_to_int("X") == 10
    assert roman_to_int("C") == 100

def test_roman_to_int_empty_string_behavior():
    """
    Test behavior for an empty string.
    Based on the implementation, an empty string will cause an IndexError 
    when accessing s[-1]. We expect an error if the input constraint (1 to 3999) 
    is violated by an empty string.
    """
    with pytest.raises(IndexError):
        roman_to_int("")