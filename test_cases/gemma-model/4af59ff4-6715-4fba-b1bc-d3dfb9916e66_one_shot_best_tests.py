import pytest
import re
from source_module import is_sri_lankan_phone_number

def test_is_sri_lankan_phone_number_valid_with_plus_sign():
    """Test case for a valid number starting with +94."""
    assert is_sri_lankan_phone_number("+94773283048") is True

def test_is_sri_lankan_phone_number_valid_with_hyphen():
    """Test case for a valid number with a hyphen separator."""
    assert is_sri_lankan_phone_number("+9477-3283048") is True

def test_is_sri_lankan_phone_number_valid_starting_with_0():
    """Test case for a valid number starting with 0."""
    assert is_sri_lankan_phone_number("0718382399") is True

def test_is_sri_lankan_phone_number_valid_with_double_zero_prefix():
    """Test case for a valid number starting with 0094."""
    assert is_sri_lankan_phone_number("0094702343221") is True

def test_is_sri_lankan_phone_number_valid_with_space_separator():
    """Test case for a valid number with a space separator."""
    assert is_sri_lankan_phone_number("075 3201568") is True

def test_is_sri_lankan_phone_number_valid_with_94_prefix():
    """Test case for a valid number starting directly with 94."""
    # Based on the regex pattern: r"^(?:0|94|\+94|0{2}94)7(0|1|2|4|5|6|7|8)(-| |)\d{7}$"
    # This case might be tricky. Let's test a structure that matches the pattern logic.
    # The pattern requires '7' immediately after the prefix.
    assert is_sri_lankan_phone_number("94773283048") is True

def test_is_sri_lankan_phone_number_invalid_wrong_last_digit():
    """Test case for an invalid number where the last digit does not match allowed set."""
    # Based on doctest: is_sri_lankan_phone_number("07779209245") -> False
    assert is_sri_lankan_phone_number("07779209245") is False

def test_is_sri_lankan_phone_number_invalid_wrong_prefix():
    """Test case for an invalid number with a prefix that doesn't match the pattern."""
    # Based on doctest: is_sri_lankan_phone_number("0957651234") -> False
    assert is_sri_lankan_phone_number("0957651234") is False

def test_is_sri_lankan_phone_number_invalid_missing_separator():
    """Test case for an invalid number missing the required separator after the 7."""
    # Test case: 0718382399 (valid) vs 07183823999 (invalid length)
    assert is_sri_lankan_phone_number("07183823999") is False

def test_is_sri_lankan_phone_number_invalid_too_short():
    """Test case for an invalid number that is too short."""
    assert is_sri_lankan_phone_number("+9477328304") is False

def test_is_sri_lankan_phone_number_invalid_non_string_input():
    """Test case for non-string input (though type hint suggests str, testing robustness)."""
    # The regex search will likely fail or raise TypeError if not string, but we test what happens.
    # Since re.search expects a string, passing None should result in False (or error depending on strictness, but bool() handles it).
    assert is_sri_lankan_phone_number(None) is False

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import is_sri_lankan_phone_number

def test_is_sri_lankan_phone_number_edge_case_boundary_digits():
    """
    FIX: Test boundary conditions for the last digit based on the regex structure.
    The regex allows digits 0, 1, 2, 4, 5, 6, 7, 8 after the separator.
    We test the allowed and disallowed last digits explicitly.
    """
    # Test case where the last digit is allowed (e.g., 8)
    assert is_sri_lankan_phone_number("+94773283048") is True
    # Test case where the last digit is disallowed (e.g., 3, which is not in {0,1,2,4,5,6,7,8})
    assert is_sri_lankan_phone_number("+94773283043") is False

def test_is_sri_lankan_phone_number_prefix_variations():
    """
    Test various valid prefixes defined in the regex: +, 94, +94, 0, 0{2}94.
    This ensures all starting conditions of the regex are covered.
    """
    # Test case: Starts with +94
    assert is_sri_lankan_phone_number("+94773283048") is True
    # Test case: Starts with 0
    assert is_sri_lankan_phone_number("0718382399") is True
    # Test case: Starts with 0094 (0{2}94)
    assert is_sri_lankan_phone_number("0094702343221") is True
    # Test case: Starts with 94 (implicitly covered by the structure if the regex handles it, but good to test explicitly if possible)
    # Note: The regex is `^(?:0|94|\+94|0{2}94)7...`. It seems '94' alone might not match if it's not followed by 7.
    # Let's test a case that relies on the '94' part of the prefix group.
    # Based on the regex: `(?:0|94|\+94|0{2}94)7...`
    # If the input is "9477...", it should match the '94' part.
    assert is_sri_lankan_phone_number("94773283048") is True

def test_is_sri_lankan_phone_number_separator_variations():
    """
    Test all allowed separators: '-', ' ', and no separator (implied by the structure if the regex allows it,
    but the regex explicitly requires (-| |) after the 7).
    We test the explicit separators mentioned in doctests.
    """
    # Test case: Separator is hyphen
    assert is_sri_lankan_phone_number("+9477-3283048") is True
    # Test case: Separator is space
    assert is_sri_lankan_phone_number("075 3201568") is True
    # Test case: No separator (should fail based on regex requiring (-| |))
    assert is_sri_lankan_phone_number("+94773283048") is False

def test_is_sri_lankan_phone_number_negative_cases():
    """
    Test known failing cases from the documentation to ensure they return False.
    This covers the branch where the pattern does not match.
    """
    # Test case: Known False case 1
    assert is_sri_lankan_phone_number("07779209245") is False
    # Test case: Known False case 2
    assert is_sri_lankan_phone_number("0957651234") is False
    # Test case: Completely invalid format
    assert is_sri_lankan_phone_number("1234567890") is False
    # Test case: Too short