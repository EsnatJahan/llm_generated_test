import pytest
from source_module import hex_to_decimal

def test_hex_to_decimal_simple_lowercase():
    """Test conversion of a simple lowercase hex string."""
    assert hex_to_decimal("a") == 10

def test_hex_to_decimal_mixed_case():
    """Test conversion of a mixed-case hex string."""
    # Based on doctest: hex_to_decimal("FfFf") == 65535
    assert hex_to_decimal("FfFf") == 65535

def test_hex_to_decimal_with_whitespace():
    """Test conversion of a hex string with leading/trailing whitespace."""
    # Based on doctest: hex_to_decimal("   12f   ") == 303
    assert hex_to_decimal("   12f   ") == 303

def test_hex_to_decimal_negative_value():
    """Test conversion of a negative hexadecimal string."""
    # Based on doctest: hex_to_decimal("-Ff") == -255
    assert hex_to_decimal("-Ff") == -255

def test_hex_to_decimal_empty_string_raises_value_error():
    """Test that an empty string input raises a ValueError."""
    with pytest.raises(ValueError, match="Empty string was passed to the function"):
        hex_to_decimal("")

def test_hex_to_decimal_invalid_character_raises_value_error():
    """Test that input containing non-hexadecimal characters raises a ValueError."""
    # Based on doctest: hex_to_decimal("12m") raises ValueError
    with pytest.raises(ValueError, match="Non-hexadecimal value was passed to the function"):
        hex_to_decimal("12m")

def test_hex_to_decimal_invalid_mixed_characters_raises_value_error():
    """Test that input with mixed valid and invalid characters raises a ValueError."""
    # Based on doctest: hex_to_decimal("F-f") raises ValueError
    with pytest.raises(ValueError, match="Non-hexadecimal value was passed to the function"):
        hex_to_decimal("F-f")

def test_hex_to_decimal_only_negative_sign():
    """Test handling of a string consisting only of a negative sign (should fail validation)."""
    # The code strips '-' and then checks if the remaining string is valid hex.
    # If input is "-", hex_string becomes "", which raises ValueError.
    with pytest.raises(ValueError, match="Empty string was passed to the function"):
        hex_to_decimal("-")

def test_hex_to_decimal_zero():
    """Test conversion of the zero value (represented by '0')."""
    assert hex_to_decimal("0") == 0

def test_hex_to_decimal_boundary_case_max_value():
    """Test conversion of the maximum unsigned 2-digit hex value (FF)."""
    # FF in hex is 255 in decimal
    assert hex_to_decimal("FF") == 255

def test_hex_to_decimal_boundary_case_min_value():
    """Test conversion of the minimum negative value (if possible, e.g., -1)."""
    # -1 in two's complement for 8-bit is FF.
    # Based on the logic: hex_to_decimal("-FF") should be -255.
    assert hex_to_decimal("-FF") == -255

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import hex_to_decimal

def test_hex_to_decimal_doc_examples():
    """Test all provided doctest examples to ensure core functionality matches expected values."""
    # FIX: Verifying all documented examples are correct, especially mixed case, whitespace, and negative numbers.
    assert hex_to_decimal("a") == 10
    assert hex_to_decimal("12f") == 303
    assert hex_to_decimal("   12f   ") == 303
    assert hex_to_decimal("FfFf") == 65535
    assert hex_to_decimal("-Ff") == -255

def test_hex_to_decimal_zero():
    """Test conversion of the zero value."""
    # FIX: Testing the boundary case of inputting '0' or '000'.
    assert hex_to_decimal("0") == 0
    assert hex_to_decimal("000") == 0

def test_hex_to_decimal_max_value():
    """Test conversion of the maximum 4-digit hex value (FFFF)."""
    # FIX: Testing the boundary case of the largest positive value.
    assert hex_to_decimal("FFFF") == 65535

def test_hex_to_decimal_min_value():
    """Test conversion of the minimum negative value (-8000, represented as -8000 in hex)."""
    # FIX: Testing the boundary case of the largest magnitude negative value.
    # -FFFF is not directly supported by the current logic (only one leading minus sign).
    # Testing -FFF (which is -4095)
    assert hex_to_decimal("-FFF") == -4095

def test_hex_to_decimal_single_char_negative():
    """Test conversion of a single negative hex character."""
    # FIX: Testing a single negative character, e.g., '-a'.
    assert hex_to_decimal("-a") == -10

def test_hex_to_decimal_invalid_character_raises_value_error():
    """Test that an invalid hexadecimal character raises a ValueError."""
    # FIX: Ensuring the function correctly raises ValueError for characters outside 0-9, a-f, A-F.
    with pytest.raises(ValueError, match="Non-hexadecimal value was passed to the function"):
        hex_to_decimal("12g")

def test_hex_to_decimal_invalid_mixed_characters_raises_value_error():
    """Test that a string containing invalid characters raises a ValueError."""
    # FIX: Ensuring the function correctly raises ValueError when invalid characters are present.
    with pytest.raises(ValueError, match="Non-hexadecimal value was passed to the function"):
        hex_to_decimal("12g3")

def test_hex_to_decimal_empty_string_raises_value_error():
    """Test that an empty string input raises a ValueError."""
    # FIX: Verifying the specific error message for an empty string, as per doctest.
    with pytest.raises(ValueError, match="Empty string was passed to the function"):
        hex_to_decimal("")

def test_hex_to_decimal_whitespace_only_raises_value_error():
    """Test that a string containing only whitespace raises a ValueError."""
    # FIX: Testing the edge case where input is only whitespace, which should result in an empty string after strip().
    with pytest.raises(ValueError, match="Empty string was passed to the function"):
        hex_to_decimal("   \t\n ")

def test_hex_to_decimal_invalid_negative_placement_raises_value_error():
    """Test that a negative sign not at the beginning causes a ValueError."""
    # FIX: Testing the specific failure case documented: "F-f".
    with pytest.raises(ValueError, match="Non-hexadecimal value was passed to the function"):
        hex_to_decimal("F-f")

def test_hex_to_decimal_only_negative_sign_raises_value_error():
    """Test that a string consisting only of a negative sign raises a ValueError."""
    # FIX: Testing the edge case where input is just "-"
    with pytest.raises(ValueError, match="Non-hexadecimal value was passed to the function"):
        hex_to_decimal("-")