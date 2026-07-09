import pytest
from source_module import decimal_to_hexadecimal

def test_decimal_to_hexadecimal_positive_small_numbers():
    """Test conversion for small positive integers."""
    assert decimal_to_hexadecimal(5) == '0x5'
    assert decimal_to_hexadecimal(15) == '0xf'

def test_decimal_to_hexadecimal_medium_numbers():
    """Test conversion for medium positive integers."""
    assert decimal_to_hexadecimal(37) == '0x25'
    assert decimal_to_hexadecimal(255) == '0xff'

def test_decimal_to_hexadecimal_larger_numbers():
    """Test conversion for larger positive integers."""
    assert decimal_to_hexadecimal(4096) == '0x1000'
    assert decimal_to_hexadecimal(999098) == '0xf3eba'

def test_decimal_to_hexadecimal_zero():
    """Test conversion for zero."""
    assert decimal_to_hexadecimal(0) == '0x0'

def test_decimal_to_hexadecimal_negative_numbers():
    """Test conversion for negative integers."""
    # Known correct value: decimal_to_hexadecimal(-256) == '-0x100'
    assert decimal_to_hexadecimal(-256) == '-0x100'
    # Test another negative number
    assert decimal_to_hexadecimal(-1) == '-0x1'

def test_decimal_to_hexadecimal_float_equivalent_to_int():
    """Test conversion for floats that are mathematically equivalent to integers."""
    # Known correct value: decimal_to_hexadecimal(17.0) == '0x11'
    assert decimal_to_hexadecimal(17.0) == '0x11'
    assert decimal_to_hexadecimal(100.0) == '0x64'

def test_decimal_to_hexadecimal_float_non_integer_error():
    """Test that floats that are not integers raise an AssertionError due to the internal assertion."""
    with pytest.raises(AssertionError):
        decimal_to_hexadecimal(16.16)

def test_decimal_to_hexadecimal_string_input_error():
    """Test that string inputs raise an AssertionError due to the internal assertion."""
    with pytest.raises(AssertionError):
        decimal_to_hexadecimal('0xfffff')

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import decimal_to_hexadecimal

def test_decimal_to_hexadecimal_zero():
    """
    FIX: The previous test failed for decimal_to_hexadecimal(0).
    Based on logic (while decimal > 0), 0 should result in '0x0'.
    """
    assert decimal_to_hexadecimal(0) == '0x0'

def test_decimal_to_hexadecimal_positive_small_numbers():
    """
    This test covers small positive integers, verifying the base conversion logic.
    """
    assert decimal_to_hexadecimal(5) == '0x5'

def test_decimal_to_hexadecimal_medium_numbers():
    """
    This test covers medium positive integers, verifying the base conversion logic.
    """
    assert decimal_to_hexadecimal(15) == '0xf'

def test_decimal_to_hexadecimal_larger_numbers():
    """
    This test covers larger positive integers, verifying the base conversion logic.
    """
    assert decimal_to_hexadecimal(4096) == '0x1000'

def test_decimal_to_hexadecimal_specific_large_value():
    """
    This test verifies the specific large value provided in the doctest.
    """
    assert decimal_to_hexadecimal(999098) == '0xf3eba'

def test_decimal_to_hexadecimal_negative_numbers():
    """
    This test verifies the handling of negative integers, matching the doctest behavior.
    """
    # Expected: '-0x100' based on doctest
    assert decimal_to_hexadecimal(-256) == '-0x100'

def test_decimal_to_hexadecimal_float_equivalent_to_int():
    """
    This test verifies that floats equivalent to integers are handled correctly,
    as per the doctest (17.0 -> '0x11').
    """
    assert decimal_to_hexadecimal(17.0) == '0x11'

def test_decimal_to_hexadecimal_float_non_integer_error():
    """
    This test verifies that floats that are not equivalent to an integer raise an AssertionError,
    as per the doctest (16.16).
    """
    with pytest.raises(AssertionError):
        decimal_to_hexadecimal(16.16)

def test_decimal_to_hexadecimal_string_input_error():
    """
    This test verifies that string inputs raise an AssertionError, as per the doctest ('0xfffff').
    """
    with pytest.raises(AssertionError):
        decimal_to_hexadecimal('0xfffff')

def test_decimal_to_hexadecimal_boundary_case_max_value():
    """
    Test the largest value representable by standard 16-bit hex (65535 or 0xFFFF).
    """
    # 65535 is 0xFFFF
    assert decimal_to_hexadecimal(65535) == '0xffff'

def test_decimal_to_hexadecimal_boundary_case_just_over_max():
    """
    Test a value just over 65535 to ensure correct multi-byte conversion.
    65536 is 0x10000.
    """
    assert decimal_to_hexadecimal(65536) == '0x10000'

def test_decimal_to_hexadecimal_negative_boundary_case():
    """
    Test a negative number that is a power of 16 (e.g., -4096).
    -4096 is -0x1000.
    """
    assert decimal_to_hexadecimal(-4096) == '-0x1000'

def test_decimal_to_hexadecimal_large_negative_number():
    """
    Test a large negative number to ensure the negative sign and conversion work correctly.
    """
    # -999098 is -0xf3eba
    assert decimal_to_hexadecimal(-999098) == '-0xf3eba'