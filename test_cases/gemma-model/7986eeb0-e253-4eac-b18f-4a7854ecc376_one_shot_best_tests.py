import pytest
from source_module import hex_to_decimal

def test_hex_to_decimal_single_char():
    """Test conversion of a single hexadecimal character."""
    assert hex_to_decimal("a") == 10

def test_hex_to_decimal_multiple_chars_mixed_case():
    """Test conversion of a mixed-case hexadecimal string."""
    assert hex_to_decimal("12f") == 303

def test_hex_to_decimal_with_whitespace():
    """Test conversion of a hexadecimal string with leading/trailing whitespace."""
    assert hex_to_decimal("   12f   ") == 303

def test_hex_to_decimal_uppercase():
    """Test conversion of an entirely uppercase hexadecimal string."""
    assert hex_to_decimal("FfFf") == 65535

def test_hex_to_decimal_negative_value():
    """Test conversion of a hexadecimal string starting with a minus sign."""
    assert hex_to_decimal("-Ff") == -255

def test_hex_to_decimal_empty_string_raises_value_error():
    """Test that an empty string raises a ValueError."""
    with pytest.raises(ValueError, match="Empty string was passed to the function"):
        hex_to_decimal("")

def test_hex_to_decimal_invalid_character_raises_value_error():
    """Test that a string containing a non-hexadecimal character raises a ValueError."""
    with pytest.raises(ValueError, match="Non-hexadecimal value was passed to the function"):
        hex_to_decimal("12m")

def test_hex_to_decimal_invalid_mixed_characters_raises_value_error():
    """Test that a string with mixed valid and invalid characters raises a ValueError."""
    with pytest.raises(ValueError, match="Non-hexadecimal value was passed to the function"):
        hex_to_decimal("F-f")