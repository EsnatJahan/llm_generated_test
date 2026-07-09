import pytest
from source_module import oct_to_decimal

def test_oct_to_decimal_empty_string_raises_value_error():
    """Test that an empty string input raises a ValueError."""
    with pytest.raises(ValueError, match="Empty string was passed to the function"):
        oct_to_decimal("")

def test_oct_to_decimal_whitespace_stripped_correctly():
    """Test that leading/trailing whitespace is stripped correctly."""
    # Based on doctest: oct_to_decimal(" 12   ") == 10
    assert oct_to_decimal(" 12   ") == 10

def test_oct_to_decimal_positive_single_digit():
    """Test conversion of a single positive octal digit."""
    # Based on doctest: oct_to_decimal("1") == 1
    assert oct_to_decimal("1") == 1

def test_oct_to_decimal_zero():
    """Test conversion of '0'."""
    # Based on doctest: oct_to_decimal("0") == 0
    assert oct_to_decimal("0") == 0

def test_oct_to_decimal_positive_multi_digit():
    """Test conversion of a positive multi-digit octal number."""
    # Based on doctest: oct_to_decimal("12") == 10 (1*8^1 + 2*8^0 = 8 + 2 = 10)
    assert oct_to_decimal("12") == 10

def test_oct_to_decimal_negative_single_digit():
    """Test conversion of a negative single-digit octal number."""
    # Based on doctest: oct_to_decimal("-1") should result in -1 (since 1 is 1 decimal)
    # The logic handles the sign separately. -1 octal is interpreted as -1 decimal.
    assert oct_to_decimal("-1") == -1

def test_oct_to_decimal_negative_multi_digit():
    """Test conversion of a negative multi-digit octal number."""
    # Based on doctest: oct_to_decimal("-45") == -37 (4*8^1 + 5*8^0 = 32 + 5 = 37)
    assert oct_to_decimal("-45") == -37

def test_oct_to_decimal_negative_large_number():
    """Test conversion of a large negative octal number."""
    # Based on doctest: oct_to_decimal("-4055") == -2093
    # 4055 octal: 4*8^3 + 0*8^2 + 5*8^1 + 5*8^0 = 4*512 + 0 + 40 + 5 = 2048 + 45 = 2093
    assert oct_to_decimal("-4055") == -2093

def test_oct_to_decimal_valid_octal_digits_only():
    """Test a valid octal string composed only of digits 0-7."""
    # Test case: 77 (7*8 + 7 = 63)
    assert oct_to_decimal("77") == 63

def test_oct_to_decimal_invalid_character_raises_value_error():
    """Test that input containing non-octal characters raises a ValueError."""
    # Based on doctest: oct_to_decimal("e") raises ValueError
    with pytest.raises(ValueError, match="Non-octal value was passed to the function"):
        oct_to_decimal("e")

def test_oct_to_decimal_invalid_digit_raises_value_error():
    """Test that input containing digits outside the 0-7 range raises a ValueError."""
    # Based on doctest: oct_to_decimal("8") raises ValueError
    with pytest.raises(ValueError, match="Non-octal value was passed to the function"):
        oct_to_decimal("8")

def test_oct_to_decimal_mixed_invalid_input_raises_value_error():
    """Test that mixed invalid input (like "2-0Fm") raises a ValueError."""
    # Based on doctest: oct_to_decimal("2-0Fm") raises ValueError