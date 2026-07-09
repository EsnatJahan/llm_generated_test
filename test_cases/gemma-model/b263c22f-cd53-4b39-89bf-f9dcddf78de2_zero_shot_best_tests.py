import pytest
from source_module import hex_to_bin

def test_hex_to_bin_normal_case_ac():
    """Test conversion of 'AC' hexadecimal to its binary equivalent."""
    # Known correct value: hex_to_bin("AC") == 10101100
    assert hex_to_bin("AC") == 10101100

def test_hex_to_bin_normal_case_9a4():
    """Test conversion of '9A4' hexadecimal to its binary equivalent."""
    # Known correct value: hex_to_bin("9A4") == 100110100100
    assert hex_to_bin("9A4") == 100110100100

def test_hex_to_bin_with_whitespace():
    """Test conversion of hexadecimal string with leading/trailing whitespace."""
    # Known correct value: hex_to_bin("   12f   ") == 100101111
    assert hex_to_bin("   12f   ") == 100101111

def test_hex_to_bin_all_uppercase():
    """Test conversion of all uppercase hex characters ('FfFf')."""
    # Known correct value: hex_to_bin("FfFf") == 1111111111111111
    assert hex_to_bin("FfFf") == 1111111111111111

def test_hex_to_bin_negative_value():
    """Test conversion of a negative hexadecimal string ('-fFfF')."""
    # Known correct value: hex_to_bin("-fFfF") == -1111111111111111
    assert hex_to_bin("-fFfF") == -1111111111111111

def test_hex_to_bin_empty_string_raises_value_error():
    """Test that an empty string input raises a ValueError."""
    with pytest.raises(ValueError, match="No value was passed to the function"):
        hex_to_bin("")

def test_hex_to_bin_whitespace_only_raises_value_error():
    """Test that a string containing only whitespace raises a ValueError."""
    with pytest.raises(ValueError, match="No value was passed to the function"):
        hex_to_bin("   ")

def test_hex_to_bin_invalid_hex_characters_raises_value_error():
    """Test that a string with invalid hexadecimal characters raises a ValueError."""
    with pytest.raises(ValueError, match="Invalid value was passed to the function"):
        hex_to_bin("G123")

def test_hex_to_bin_mixed_case_positive():
    """Test conversion with mixed case positive hex input."""
    # Test case: 'aBc' -> 10101100 (same as 'AC')
    assert hex_to_bin("aBc") == 10101100

def test_hex_to_bin_single_digit():
    """Test conversion with a single hexadecimal digit."""
    # Test 'A' (10) -> 1010
    assert hex_to_bin("A") == 1010

def test_hex_to_bin_zero():
    """Test conversion of zero ('0')."""
    # 0 in binary is 0
    assert hex_to_bin("0") == 0

def test_hex_to_bin_boundary_case_max_value_for_32bit_positive():
    """Test a large positive hex number (e.g., FFFFFFFF)."""
    # FFFFFFFF in hex is 4294967295 in decimal.
    # Binary representation should be 32 ones.
    expected_binary_str = "11111111111111111111111111111111"
    expected_int = int(expected_binary_str, 2)
    assert hex_to_bin("FFFFFFFF") == expected_int

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import hex_to_bin

def test_hex_to_bin_doc_test_ac():
    """Test hex_to_bin with the documented example 'AC'."""
    # FIX: Verify the documented behavior for "AC" -> 10101100 (decimal 172)
    assert hex_to_bin("AC") == 10101100

def test_hex_to_bin_doc_test_9a4():
    """Test hex_to_bin with the documented example '9A4'."""
    # FIX: Verify the documented behavior for "9A4" -> 100110100100 (decimal 3300)
    assert hex_to_bin("9A4") == 100110100100

def test_hex_to_bin_with_whitespace():
    """Test hex_to_bin handling of leading/trailing whitespace as per doctest."""
    # FIX: Verify the documented behavior for "   12f   " -> 100101111 (decimal 375)
    assert hex_to_bin("   12f   ") == 100101111

def test_hex_to_bin_all_uppercase():
    """Test hex_to_bin with all uppercase hex characters."""
    # Test case for robustness: FfFf -> 1111111111111111 (decimal 65535)
    assert hex_to_bin("FfFf") == 1111111111111111

def test_hex_to_bin_negative_value():
    """Test hex_to_bin handling of a leading negative sign."""
    # FIX: Verify the documented behavior for "-fFfF" -> -1111111111111111
    assert hex_to_bin("-fFfF") == -1111111111111111

def test_hex_to_bin_empty_string_raises_value_error():
    """Test that an empty string input raises a ValueError as documented."""
    # FIX: Ensure the function raises ValueError for an empty string input.
    with pytest.raises(ValueError, match="No value was passed to the function"):
        hex_to_bin("")

def test_hex_to_bin_whitespace_only_raises_value_error():
    """Test that a string containing only whitespace raises a ValueError."""
    # FIX: Ensure the function raises ValueError for whitespace-only input.
    with pytest.raises(ValueError, match="No value was passed to the function"):
        hex_to_bin("   ")

def test_hex_to_bin_invalid_characters_raises_value_error():
    """Test that input containing invalid hex characters raises a ValueError."""
    # FIX: Test case for invalid hex characters (e.g., 'G').
    with pytest.raises(ValueError, match="Invalid value was passed to the function"):
        hex_to_bin("G123")

def test_hex_to_bin_mixed_case_positive():
    """Test hex_to_bin handling mixed case positive input (e.g., 'aBc')."""
    # FIX: Test case for mixed case input, which int(..., 16) should handle correctly.
    # 'aBc' is equivalent to 'ABC' in base 16. 0xABC = 2748
    # 2748 in binary is 10101011100
    assert hex_to_bin("aBc") == 10101011100

def test_hex_to_bin_mixed_case_negative():
    """Test hex_to_bin handling mixed case negative input (e.g., '-aBc')."""
    # FIX: Test case for mixed case negative input.
    # '-aBc' is equivalent to '-ABC'. 0xABC = 2748. Expected result: -10101011100
    assert hex_to_bin("-aBc") == -10101011100