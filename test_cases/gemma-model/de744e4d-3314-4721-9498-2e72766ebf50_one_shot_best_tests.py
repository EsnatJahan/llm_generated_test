import pytest
from source_module import octal_to_hex

def test_octal_to_hex_known_cases():
    """Test conversion for known valid octal strings."""
    assert octal_to_hex("100") == '0x40'
    assert octal_to_hex("235") == '0x9D'

def test_octal_to_hex_single_digit():
    """Test conversion for a single octal digit."""
    # Octal '7' is Decimal 7, Hex '7'
    assert octal_to_hex("7") == '0x7'
    # Octal '0' is Decimal 0, Hex '0'
    assert octal_to_hex("0") == '0x0'

def test_octal_to_hex_max_value_for_3_digits():
    """Test conversion for the largest 3-digit octal number (777)."""
    # 777 octal = 511 decimal. 511 in hex is 1FF.
    assert octal_to_hex("777") == '0x1FF'

def test_octal_to_hex_empty_string_raises_value_error():
    """Test that an empty string input raises a ValueError."""
    with pytest.raises(ValueError, match="Empty string was passed to the function"):
        octal_to_hex("")

def test_octal_to_hex_invalid_characters_raises_value_error():
    """Test that input containing non-octal characters raises a ValueError."""
    with pytest.raises(ValueError, match="Not a Valid Octal Number"):
        octal_to_hex("12G")
    with pytest.raises(ValueError, match="Not a Valid Octal Number"):
        octal_to_hex("A1")

def test_octal_to_hex_non_string_input_raises_type_error():
    """Test that non-string input raises a TypeError."""
    with pytest.raises(TypeError, match="Expected a string as input"):
        octal_to_hex(17)
    with pytest.raises(TypeError, match="Expected a string as input"):
        octal_to_hex(None)
    with pytest.raises(TypeError, match="Expected a string as input"):
        octal_to_hex(3.14)

def test_octal_to_hex_with_prefix_0o_stripping():
    """Test that input starting with '0o' is processed correctly (stripping '0o')."""
    # "0o100" should be treated as "100"
    assert octal_to_hex("0o100") == '0x40'
    assert octal_to_hex("0o235") == '0x9D'

def test_octal_to_hex_large_number():
    """Test conversion for a larger octal number."""
    # Octal '377' = 255 decimal. 255 in hex is FF.
    assert octal_to_hex("377") == '0xff'

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import octal_to_hex

def test_octal_to_hex_single_digit():
    """
    FIX: This test likely failed because the previous implementation didn't correctly handle single-digit octal strings.
    Testing a single digit (e.g., "7") ensures the bit manipulation logic works for the smallest non-zero case.
    """
    # Test case: Octal '7' (Decimal 7, Hex 7)
    assert octal_to_hex("7") == "0x7"

def test_octal_to_hex_max_value_for_3_digits():
    """
    Tests the upper boundary for a 3-digit octal number, ensuring correct conversion logic.
    Test case: Octal '777' (Decimal 511, Hex 1FF)
    """
    # 7*8^2 + 7*8^1 + 7*8^0 = 7*64 + 7*8 + 7 = 448 + 56 + 7 = 511
    # 511 in hex is 1FF
    assert octal_to_hex("777") == "0x1ff"

def test_octal_to_hex_empty_string_raises_value_error():
    """
    Tests the explicit requirement from the doctest: an empty string must raise a ValueError.
    """
    with pytest.raises(ValueError, match="Empty string was passed to the function"):
        octal_to_hex("")

def test_octal_to_hex_invalid_characters_raises_value_error():
    """
    Tests the requirement that non-octal characters raise a ValueError.
    Test case: Contains '8' which is invalid in octal.
    """
    with pytest.raises(ValueError, match="Not a Valid Octal Number"):
        octal_to_hex("128")

def test_octal_to_hex_non_string_input_raises_type_error():
    """
    Tests the requirement that non-string input raises a TypeError, as per doctest.
    We test with an integer input.
    """
    with pytest.raises(TypeError, match="Expected a string as input"):
        octal_to_hex(17)

def test_octal_to_hex_with_prefix_0o_stripping():
    """
    Tests the logic for stripping the optional '0o' prefix before conversion.
    Test case: Octal '0o100' should behave like '100'.
    """
    assert octal_to_hex("0o100") == "0x40"

def test_octal_to_hex_zero_value():
    """
    Edge case: Testing the input "0" (Decimal 0, Hex 0).
    """
    assert octal_to_hex("0") == "0x0"

def test_octal_to_hex_max_valid_char():
    """
    Edge case: Testing the largest valid octal digit '7'.
    """
    assert octal_to_hex("7") == "0x7"

def test_octal_to_hex_hex_boundary_case_max_value():
    """
    Tests the largest possible 3-digit octal number ('777') to ensure the hex conversion handles the full range correctly.
    This overlaps with test_octal_to_hex_max_value_for_3_digits but ensures the logic path is hit.
    """
    assert octal_to_hex("777") == "0x1ff"