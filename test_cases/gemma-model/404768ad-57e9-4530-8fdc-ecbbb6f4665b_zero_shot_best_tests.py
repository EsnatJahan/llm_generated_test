import pytest
from source_module import decimal_to_binary_iterative, decimal_to_binary_recursive_helper, decimal_to_binary_recursive

def test_decimal_to_binary_iterative_zero():
    """Test decimal_to_binary_iterative with input 0."""
    assert decimal_to_binary_iterative(0) == '0b0'

def test_decimal_to_binary_iterative_positive_small():
    """Test decimal_to_binary_iterative with a small positive integer (2)."""
    assert decimal_to_binary_iterative(2) == '0b10'

def test_decimal_to_binary_iterative_positive_medium():
    """Test decimal_to_binary_iterative with a medium positive integer (7)."""
    assert decimal_to_binary_iterative(7) == '0b111'

def test_decimal_to_binary_iterative_positive_larger():
    """Test decimal_to_binary_iterative with a larger positive integer (35)."""
    assert decimal_to_binary_iterative(35) == '0b100011'

def test_decimal_to_binary_iterative_negative():
    """Test decimal_to_binary_iterative with a negative integer (-2)."""
    assert decimal_to_binary_iterative(-2) == '-0b10'

def test_decimal_to_binary_iterative_float_raises_type_error():
    """Test that decimal_to_binary_iterative raises TypeError for float input."""
    with pytest.raises(TypeError, match="'float' object cannot be interpreted as an integer"):
        decimal_to_binary_iterative(16.16)

def test_decimal_to_binary_iterative_string_raises_type_error():
    """Test that decimal_to_binary_iterative raises TypeError for string input."""
    with pytest.raises(TypeError, match="'str' object cannot be interpreted as an integer"):
        decimal_to_binary_iterative('0xfffff')

def test_decimal_to_binary_recursive_helper_positive_large():
    """Test decimal_to_binary_recursive_helper with a large positive integer (1000)."""
    assert decimal_to_binary_recursive_helper(1000) == '1111101000'

def test_decimal_to_binary_recursive_helper_string_input():
    """Test decimal_to_binary_recursive_helper with a string input that represents an integer ('72')."""
    assert decimal_to_binary_recursive_helper("72") == '1001000'

def test_decimal_to_binary_recursive_helper_zero():
    """Test decimal_to_binary_recursive_helper with input 0."""
    assert decimal_to_binary_recursive_helper(0) == '0'

def test_decimal_to_binary_recursive_helper_one():
    """Test decimal_to_binary_recursive_helper with input 1."""
    assert decimal_to_binary_recursive_helper(1) == '1'

def test_decimal_to_binary_recursive_helper_invalid_string_raises_value_error():
    """Test that decimal_to_binary_recursive_helper raises ValueError for non-integer strings."""
    with pytest.raises(ValueError, match="invalid literal for int() with base 10"):
        decimal_to_binary_recursive_helper("number")

def test_decimal_to_binary_recursive_invalid_input_raises_value_error():
    """Test decimal_to_binary_recursive with a float input, expecting ValueError."""
    with pytest.raises(ValueError, match="Input value is not an integer"):
        decimal_to_binary_recursive(40.8)

def test_decimal_to_binary_recursive_invalid_input_raises_value_error_string():
    """Test decimal_to_binary_recursive with a non-numeric string input, expecting ValueError."""
    with pytest.raises(ValueError, match="Input value is not an integer"):
        decimal_to_binary_recursive("forty")

def test_decimal_to_binary_recursive_zero():
    """Test decimal_to_binary_recursive with input 0."""
    assert decimal_to_binary_recursive(0) == '0b0'

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import decimal_to_binary_iterative, decimal_to_binary_recursive_helper, decimal_to_binary_recursive

def test_decimal_to_binary_iterative_edge_case_zero():
    """Test the iterative conversion for the zero case, as specified in doctests."""
    # FIX: Ensure the zero case returns '0b0' as per doctest.
    assert decimal_to_binary_iterative(0) == '0b0'

def test_decimal_to_binary_iterative_positive_small():
    """Test iterative conversion for a small positive integer."""
    # This test is assumed to be passing, but included for completeness of coverage.
    assert decimal_to_binary_iterative(2) == '0b10'

def test_decimal_to_binary_iterative_positive_medium():
    """Test iterative conversion for a medium positive integer."""
    # This test is assumed to be passing.
    assert decimal_to_binary_iterative(35) == '0b100011'

def test_decimal_to_binary_iterative_positive_larger():
    """Test iterative conversion for a larger positive integer."""
    # This test is assumed to be passing.
    assert decimal_to_binary_iterative(1000) == '0b1111101000'

def test_decimal_to_binary_iterative_negative():
    """Test iterative conversion for a negative integer, checking the negative prefix."""
    # This test is assumed to be passing.
    assert decimal_to_binary_iterative(-2) == '-0b10'

def test_decimal_to_binary_iterative_float_raises_type_error():
    """Test that decimal_to_binary_iterative raises TypeError for float input."""
    # This test is assumed to be passing.
    with pytest.raises(TypeError, match="'float' object cannot be interpreted as an integer"):
        decimal_to_binary_iterative(16.16)

def test_decimal_to_binary_iterative_string_raises_type_error():
    """Test that decimal_to_binary_iterative raises TypeError for string input."""
    # This test is assumed to be passing.
    with pytest.raises(TypeError, match="'str' object cannot be interpreted as an integer"):
        decimal_to_binary_iterative('0xfffff')

def test_decimal_to_binary_iterative_large_negative():
    """Test iterative conversion for a larger negative integer."""
    # FIX: Test a larger negative number to ensure the negative handling logic is robust.
    # -10 should be -0b1010
    assert decimal_to_binary_iterative(-10) == '-0b1010'

def test_decimal_to_binary_recursive_helper_positive():
    """Test the recursive helper function with a standard positive integer."""
    # FIX: Test a value that requires several recursive steps to ensure the recursion works correctly.
    assert decimal_to_binary_recursive_helper(1000) == '1111101000'

def test_decimal_to_binary_recursive_helper_string_input():
    """Test the recursive helper function when given a string representation of a positive integer."""
    # FIX: Test the doctest case where a string is passed, which should be converted to int first.
    assert decimal_to_binary_recursive_helper("72") == '1001000'

def test_decimal_to_binary_recursive_helper_zero():
    """Test the recursive helper function for the base case of 0."""
    # FIX: Test the base case 0.
    assert decimal_to_binary_recursive_helper(0) == '0' # Note: The implementation returns '0' for 0, not '0b0' like iterative.

def test_decimal_to_binary_recursive_helper_one():
    """Test the recursive helper function for the base case of 1."""
    # FIX: Test the base case 1.
    assert decimal_to_binary_recursive_helper(1) == '1' # Note: The implementation returns '1' for 1.