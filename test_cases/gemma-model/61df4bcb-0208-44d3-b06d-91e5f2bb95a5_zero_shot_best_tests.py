import pytest
from source_module import bin_to_decimal

def test_bin_to_decimal_positive_simple():
    """Test conversion of a simple positive binary string."""
    assert bin_to_decimal("101") == 5

def test_bin_to_decimal_with_whitespace():
    """Test conversion of a binary string with leading/trailing/internal whitespace."""
    assert bin_to_decimal(" 1010   ") == 10

def test_bin_to_decimal_zero():
    """Test conversion of the binary zero."""
    assert bin_to_decimal("0") == 0

def test_bin_to_decimal_negative_number():
    """Test conversion of a negative binary string."""
    # Based on documentation: bin_to_decimal("-11101") -> -29
    assert bin_to_decimal("-11101") == -29

def test_bin_to_decimal_empty_string_raises_value_error():
    """Test that an empty string raises a ValueError."""
    with pytest.raises(ValueError, match="Empty string was passed to the function"):
        bin_to_decimal("")

def test_bin_to_decimal_non_binary_characters_raises_value_error():
    """Test that a string containing non-binary characters raises a ValueError."""
    with pytest.raises(ValueError, match="Non-binary value was passed to the function"):
        bin_to_decimal("10a1")

def test_bin_to_decimal_non_binary_decimal_string_raises_value_error():
    """Test that a string representing a decimal number raises a ValueError."""
    with pytest.raises(ValueError, match="Non-binary value was passed to the function"):
        bin_to_decimal("39")

def test_bin_to_decimal_only_whitespace_raises_value_error():
    """Test that a string containing only whitespace raises a ValueError (after stripping)."""
    with pytest.raises(ValueError, match="Empty string was passed to the function"):
        bin_to_decimal("   ")

def test_bin_to_decimal_negative_with_whitespace():
    """Test conversion of a negative binary string with whitespace."""
    # Test case: "- 1010" -> -10
    assert bin_to_decimal("- 1010 ") == -10

def test_bin_to_decimal_single_zero():
    """Test conversion of a single zero."""
    assert bin_to_decimal("0") == 0

def test_bin_to_decimal_long_string():
    """Test conversion of a longer binary string."""
    # 1111 (15)
    assert bin_to_decimal("1111") == 15

def test_bin_to_decimal_complex_negative():
    """Test conversion of a complex negative binary string."""
    # -101 (decimal 5) -> -5
    assert bin_to_decimal("-101") == -5

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import bin_to_decimal

def test_bin_to_decimal_positive_simple():
    """Test conversion of a simple positive binary string."""
    # FIX: Re-testing a known positive case to ensure baseline correctness.
    assert bin_to_decimal("101") == 5

def test_bin_to_decimal_with_whitespace():
    """Test conversion of a binary string containing leading/trailing whitespace."""
    # FIX: Re-testing a known case involving whitespace as per doctest.
    assert bin_to_decimal(" 1010   ") == 10

def test_bin_to_decimal_zero():
    """Test conversion of the binary zero string."""
    # FIX: Re-testing the zero case.
    assert bin_to_decimal("0") == 0

def test_bin_to_decimal_negative_number():
    """Test conversion of a negative binary string."""
    # FIX: Re-testing the negative case from doctest.
    assert bin_to_decimal("-11101") == -29

def test_bin_to_decimal_empty_string_raises_value_error():
    """Test that an empty string input raises a ValueError."""
    # FIX: Testing the specific error condition for empty string input.
    with pytest.raises(ValueError, match="Empty string was passed to the function"):
        bin_to_decimal("")

def test_bin_to_decimal_non_binary_characters_raises_value_error():
    """Test that input containing non-binary characters raises a ValueError."""
    # FIX: Testing the error condition for invalid characters ('a' from doctest).
    with pytest.raises(ValueError, match="Non-binary value was passed to the function"):
        bin_to_decimal("a")

def test_bin_to_decimal_non_binary_decimal_string_raises_value_error():
    """Test that input containing decimal digits raises a ValueError."""
    # FIX: Testing the error condition for decimal digits ('39' from doctest).
    with pytest.raises(ValueError, match="Non-binary value was passed to the function"):
        bin_to_decimal("39")

def test_bin_to_decimal_only_zeros():
    """Test conversion of a string consisting only of zeros."""
    # FIX: Edge case: string of all zeros.
    assert bin_to_decimal("0000") == 0

def test_bin_to_decimal_only_ones():
    """Test conversion of a string consisting only of ones."""
    # FIX: Edge case: string of all ones (e.g., "111"). 3 ones = 7 decimal.
    assert bin_to_decimal("111") == 7

def test_bin_to_decimal_negative_with_whitespace():
    """Test conversion of a negative binary string with whitespace."""
    # FIX: Combining negative sign and whitespace handling.
    assert bin_to_decimal("- 101") == -5

def test_bin_to_decimal_long_positive():
    """Test conversion of a longer positive binary string."""
    # FIX: Test a moderately long positive number. 11011 (27)
    assert bin_to_decimal("11011") == 27

def test_bin_to_decimal_long_negative():
    """Test conversion of a longer negative binary string."""
    # FIX: Test a longer negative number. -10101 (21) -> -42
    assert bin_to_decimal("-10101") == -42

def test_bin_to_decimal_single_negative_bit():
    """Test conversion of a single negative bit (should be -1)."""
    # FIX: Boundary case: single negative bit.
    assert bin_to_decimal("-1") == -1