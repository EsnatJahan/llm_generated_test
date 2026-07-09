import pytest
from source_module import decimal_to_hexadecimal

def test_decimal_to_hexadecimal_positive_small_numbers():
    """Test conversion for small positive integers."""
    assert decimal_to_hexadecimal(5) == '0x5'
    assert decimal_to_hexadecimal(15) == '0xf'

def test_decimal_to_hexadecimal_positive_medium_numbers():
    """Test conversion for medium positive integers."""
    assert decimal_to_hexadecimal(37) == '0x25'
    assert decimal_to_hexadecimal(255) == '0xff'
    assert decimal_to_hexadecimal(4096) == '0x1000'

def test_decimal_to_hexadecimal_positive_large_number():
    """Test conversion for a larger positive integer."""
    assert decimal_to_hexadecimal(999098) == '0xf3eba'

def test_decimal_to_hexadecimal_negative_number():
    """Test conversion for negative integers."""
    # Known correct value: decimal_to_hexadecimal(-256) == '-0x100'
    assert decimal_to_hexadecimal(-256) == '-0x100'

def test_decimal_to_hexadecimal_float_equivalent_to_int():
    """Test conversion for floats that are mathematically equivalent to integers."""
    # Known correct value: decimal_to_hexadecimal(17.0) == '0x11'
    assert decimal_to_hexadecimal(17.0) == '0x11'
    assert decimal_to_hexadecimal(100.0) == '0x64' # 100 in hex is 64

def test_decimal_to_hexadecimal_zero():
    """Test conversion for zero."""
    assert decimal_to_hexadecimal(0) == '0x0'

def test_decimal_to_hexadecimal_boundary_case_max_single_digit():
    """Test conversion for the largest single-digit value (9)."""
    assert decimal_to_hexadecimal(9) == '0x9'

def test_decimal_to_hexadecimal_boundary_case_max_hex_digit():
    """Test conversion for the largest value that results in 'f' (15)."""
    assert decimal_to_hexadecimal(15) == '0xf'

def test_decimal_to_hexadecimal_float_non_integer_error():
    """Test that floats that are not equivalent to integers raise an AssertionError."""
    with pytest.raises(AssertionError):
        # Based on doctest: decimal_to_hexadecimal(16.16) should fail
        decimal_to_hexadecimal(16.16)

def test_decimal_to_hexadecimal_string_input_error():
    """Test that string inputs raise an AssertionError."""
    with pytest.raises(AssertionError):
        # Based on doctest: decimal_to_hexadecimal('0xfffff') should fail
        decimal_to_hexadecimal('0xfffff')

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import decimal_to_hexadecimal

def test_decimal_to_hexadecimal_zero():
    """
    FIX: The previous test failed for decimal_to_hexadecimal(0).
    Tracing the logic: decimal=0. The while loop (while decimal > 0) is skipped.
    hexadecimal remains "". It returns "0x".
    The expected result should be '0x0'.
    """
    assert decimal_to_hexadecimal(0) == '0x0'

def test_decimal_to_hexadecimal_negative_boundary():
    """
    FIX: Testing a negative number that results in a power of 16 boundary.
    -256 is 16*16, which is 0x100. Expected: '-0x100'.
    This verifies the negative handling and the loop termination for powers of 16.
    """
    assert decimal_to_hexadecimal(-256) == '-0x100'

def test_decimal_to_hexadecimal_float_equivalent_to_int_edge_case():
    """
    FIX: Testing a float that is equivalent to an integer, specifically one that
    results in a specific hex value, like 17.0 (which is 0x11).
    This confirms the float-to-int conversion works as expected.
    """
    assert decimal_to_hexadecimal(17.0) == '0x11'

def test_decimal_to_hexadecimal_large_number_just_under_power_of_16():
    """
    NEW TEST: Testing a number just below a power of 16 (e.g., 4095 = 0xfff).
    This ensures the loop correctly handles the maximum value for 3 hex digits (F).
    """
    # 4095 = 15*256 + 255 = 15*16^2 + 15*16^1 + 15*16^0 -> FFF
    assert decimal_to_hexadecimal(4095) == '0xfff'

def test_decimal_to_hexadecimal_large_number_just_over_power_of_16():
    """
    NEW TEST: Testing a number just over a power of 16 (e.g., 4096 = 0x1000).
    This verifies the correct handling of the carry-over to the next magnitude (1 followed by three zeros).
    """
    assert decimal_to_hexadecimal(4096) == '0x1000'

def test_decimal_to_hexadecimal_max_value_for_byte():
    """
    NEW TEST: Testing the maximum value representable by a single hex digit (15).
    This checks the base case for the remainder calculation.
    """
    assert decimal_to_hexadecimal(15) == '0xf'

def test_decimal_to_hexadecimal_max_value_for_byte_plus_one():
    """
    NEW TEST: Testing the value immediately following the max single digit (16).
    16 should result in '0x10'.
    """
    assert decimal_to_hexadecimal(16) == '0x10'

def test_decimal_to_hexadecimal_large_negative_number():
    """
    NEW TEST: Testing a larger negative number to ensure the sign handling and
    magnitude conversion are correct.
    -4097 should be -(0x1001).
    """
    # 4097 = 1 * 4096 + 1 = 1 * 16^3 + 0*16^2 + 0*16^1 + 1*16^0
    assert decimal_to_hexadecimal(-4097) == '-0x1001'

def test_decimal_to_hexadecimal_float_error_case():
    """
    NEW TEST: Verifying that a float that is NOT equivalent to an integer raises an AssertionError,
    as per the doctest expectation for 16.16.
    """
    with pytest.raises(AssertionError):
        decimal_to_hexadecimal(16.16)