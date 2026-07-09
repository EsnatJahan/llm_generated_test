import pytest
from source_module import bin_to_decimal

def test_bin_to_decimal_positive_simple():
    """Test conversion of a simple positive binary string."""
    assert bin_to_decimal("101") == 5

def test_bin_to_decimal_with_whitespace():
    """Test conversion of a binary string with leading/trailing/internal whitespace."""
    assert bin_to_decimal(" 1010   ") == 10

def test_bin_to_decimal_zero():
    """Test conversion of the binary string "0"."""
    assert bin_to_decimal("0") == 0

def test_bin_to_decimal_negative():
    """Test conversion of a negative binary string."""
    assert bin_to_decimal("-11101") == -29

def test_bin_to_decimal_empty_string_raises_value_error():
    """Test that an empty string input raises a ValueError."""
    with pytest.raises(ValueError, match="Empty string was passed to the function"):
        bin_to_decimal("")

def test_bin_to_decimal_non_binary_character_raises_value_error():
    """Test that input containing non-binary characters raises a ValueError."""
    with pytest.raises(ValueError, match="Non-binary value was passed to the function"):
        bin_to_decimal("a")

def test_bin_to_decimal_non_binary_string_raises_value_error():
    """Test that input containing decimal digits raises a ValueError."""
    with pytest.raises(ValueError, match="Non-binary value was passed to the function"):
        bin_to_decimal("39")

def test_bin_to_decimal_mixed_case_binary():
    """Test conversion with mixed case binary characters (should fail validation)."""
    with pytest.raises(ValueError, match="Non-binary value was passed to the function"):
        bin_to_decimal("10A1")