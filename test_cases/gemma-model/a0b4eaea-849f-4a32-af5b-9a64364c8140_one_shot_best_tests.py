import pytest
from source_module import roman_to_int, int_to_roman

def test_roman_to_int_known_values():
    """Tests roman_to_int against known correct values from documentation."""
    tests = {
        "III": 3,
        "CLIV": 154,
        "MIX": 1009,
        "MMD": 2500,
        "MMMCMXCIX": 3999
    }
    for roman, expected in tests.items():
        assert roman_to_int(roman) == expected

def test_roman_to_int_basic_cases():
    """Tests roman_to_int with simple and mixed numeral cases."""
    # Basic cases
    assert roman_to_int("III") == 3
    assert roman_to_int("IV") == 4
    assert roman_to_int("IX") == 9
    assert roman_to_int("LVIII") == 58  # L=50, V=5, III=3 -> 58
    assert roman_to_int("MCMXCIV") == 1994 # M=1000, CM=900, XC=90, IV=4 -> 1994

def test_roman_to_int_boundary_conditions():
    """Tests roman_to_int near boundaries (e.g., 1, 3999)."""
    # Minimum value
    assert roman_to_int("I") == 1
    # Maximum value
    assert roman_to_int("MMMCMXCIX") == 3999

def test_roman_to_int_mixed_subtractive_cases():
    """Tests roman_to_int specifically focusing on subtractive notation."""
    # Test cases involving subtraction (IV, IX, XL, XC, CD, CM)
    assert roman_to_int("XL") == 40
    assert roman_to_int("CM") == 900
    assert roman_to_int("CD") == 400
    assert roman_to_int("XC") == 90
    assert roman_to_int("CMXCIX") == 999 # CM=900, XC=90, IX=9

def test_roman_to_int_large_numbers():
    """Tests roman_to_int for larger numbers within the 3999 range."""
    # Test a number composed of multiple thousands
    assert roman_to_int("MMMDCCCLXXXVIII") == 3888

def test_int_to_roman_known_values():
    """Tests int_to_roman against known correct values from documentation."""
    tests = {
        3: "III",
        154: "CLIV",
        1009: "MIX",
        2500: "MMD",
        3999: "MMMCMXCIX"
    }
    for number, expected in tests.items():
        assert int_to_roman(number) == expected

def test_int_to_roman_basic_cases():
    """Tests int_to_roman with small integer values."""
    assert int_to_roman(1) == "I"
    assert int_to_roman(3) == "III"
    assert int_to_roman(4) == "IV"
    assert int_to_roman(5) == "V"
    assert int_to_roman(8) == "VIII"
    assert int_to_roman(10) == "X"

def test_int_to_roman_mid_range_cases():
    """Tests int_to_roman for numbers in the middle range."""
    assert int_to_roman(9) == "IX"
    assert int_to_roman(40) == "XL"
    assert int_to_roman(50) == "L"
    assert int_to_roman(99) == "XCIX"
    assert int_to_roman(1994) == "MCMXCIV"

def test_int_to_roman_boundary_conditions():
    """Tests int_to_roman near boundaries (e.g., 3999, 4000 boundary check)."""
    # Maximum valid input