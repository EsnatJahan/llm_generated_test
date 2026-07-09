import pytest
from source_module import oct_to_decimal

def test_oct_to_decimal_empty_string_raises_value_error():
    """Test that an empty string input raises a ValueError."""
    with pytest.raises(ValueError, match="Empty string was passed to the function"):
        oct_to_decimal("")

def test_oct_to_decimal_negative_string_raises_value_error():
    """Test that a string consisting only of a hyphen raises a ValueError."""
    with pytest.raises(ValueError, match="Non-octal value was passed to the function"):
        oct_to_decimal("-")

def test_oct_to_decimal_non_octal_character_raises_value_error():
    """Test that input containing non-octal characters raises a ValueError."""
    with pytest.raises(ValueError, match="Non-octal value was passed to the function"):
        oct_to_decimal("e")

def test_oct_to_decimal_non_octal_digit_raises_value_error():
    """Test that input containing non-octal digits raises a ValueError."""
    with pytest.raises(ValueError, match="Non-octal value was passed to the function"):
        oct_to_decimal("8")

def test_oct_to_decimal_mixed_negative_and_non_octal_raises_value_error():
    """Test that a mixed string like '-e' raises a ValueError."""
    with pytest.raises(ValueError, match="Non-octal value was passed to the function"):
        oct_to_decimal("-e")

def test_oct_to_decimal_valid_single_digit():
    """Test conversion of a single valid octal digit '1' to decimal."""
    assert oct_to_decimal("1") == 1

def test_oct_to_decimal_valid_zero():
    """Test conversion of '0' to decimal."""
    assert oct_to_decimal("0") == 0

def test_oct_to_decimal_valid_multi_digit():
    """Test conversion of a multi-digit octal string '12' to decimal (10)."""
    assert oct_to_decimal("12") == 10

def test_oct_to_decimal_with_leading_spaces():
    """Test conversion of an octal string with leading and trailing spaces."""
    assert oct_to_decimal(" 12   ") == 10

def test_oct_to_decimal_negative_value():
    """Test conversion of a negative octal string '-45' to decimal (-37)."""
    assert oct_to_decimal("-45") == -37

def test_oct_to_decimal_negative_large_value():
    """Test conversion of a negative large octal string '-4055' to decimal (-2093)."""
    assert oct_to_decimal("-4055") == -2093

def test_oct_to_decimal_valid_large_number():
    """Test conversion of a larger valid octal number (e.g., '777') to decimal."""
    # 777 octal = 7*64 + 7*8 + 7*1 = 448 + 56 + 7 = 511
    assert oct_to_decimal("777") == 511

def test_oct_to_decimal_valid_max_digit():
    """Test conversion using the maximum valid octal digit '7'."""
    # 7 octal = 7
    assert oct_to_decimal("7") == 7

def test_oct_to_decimal_valid_boundary_digit():
    """Test conversion using the boundary valid octal digit '0'."""
    assert oct_to_decimal("000") == 0