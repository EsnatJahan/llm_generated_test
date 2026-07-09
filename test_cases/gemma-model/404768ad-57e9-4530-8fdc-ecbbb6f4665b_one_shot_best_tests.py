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
    """Test decimal_to_binary_iterative raises TypeError for float input."""
    with pytest.raises(TypeError, match="'float' object cannot be interpreted as an integer"):
        decimal_to_binary_iterative(16.16)

def test_decimal_to_binary_iterative_string_raises_type_error():
    """Test decimal_to_binary_iterative raises TypeError for string input."""
    with pytest.raises(TypeError, match="'str' object cannot be interpreted as an integer"):
        decimal_to_binary_iterative('0xfffff')

def test_decimal_to_binary_recursive_helper_positive_large():
    """Test decimal_to_binary_recursive_helper with a large positive integer (1000)."""
    assert decimal_to_binary_recursive_helper(1000) == '1111101000'

def test_decimal_to_binary_recursive_helper_string_input():
    """Test decimal_to_binary_recursive_helper with a string input ("72")."""
    assert decimal_to_binary_recursive_helper("72") == '1001000'

def test_decimal_to_binary_recursive_helper_zero():
    """Test decimal_to_binary_recursive_helper with input 0."""
    assert decimal_to_binary_recursive_helper(0) == '0'

def test_decimal_to_binary_recursive_helper_one():
    """Test decimal_to_binary_recursive_helper with input 1."""
    assert decimal_to_binary_recursive_helper(1) == '1'

def test_decimal_to_binary_recursive_helper_invalid_string_raises_value_error():
    """Test decimal_to_binary_recursive_helper raises ValueError for non-integer string input."""
    with pytest.raises(ValueError, match="invalid literal for int() with base 10"):
        decimal_to_binary_recursive_helper("number")

def test_decimal_to_binary_recursive_invalid_type_raises_value_error():
    """Test decimal_to_binary_recursive_helper raises ValueError for non-integer type input (e.g., float)."""
    with pytest.raises(ValueError, match="invalid literal for int() with base 10"):
        decimal_to_binary_recursive_helper(16.16)

def test_decimal_to_binary_recursive_raises_value_error_for_float():
    """Test decimal_to_binary_recursive raises ValueError when input is a float."""
    with pytest.raises(ValueError, match="Input value is not an integer"):
        decimal_to_binary_recursive(40.8)

def test_decimal_to_binary_recursive_raises_value_error_for_non_numeric_string():
    """Test decimal_to_binary_recursive raises ValueError when input is a non-numeric string."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import decimal_to_binary_iterative, decimal_to_binary_recursive_helper, decimal_to_binary_recursive

def test_decimal_to_binary_iterative_edge_case_zero():
    """Test the iterative conversion for the edge case of 0, ensuring it returns '0b0'."""
    # FIX: Ensure the zero case is explicitly tested, although it might be covered by existing tests.
    assert decimal_to_binary_iterative(0) == '0b0'

def test_decimal_to_binary_iterative_negative_boundary():
    """Test the iterative conversion for a small negative number (-2), checking the negative prefix."""
    # FIX: Test the negative path explicitly to ensure the logic for negative numbers is correct.
    assert decimal_to_binary_iterative(-2) == '-0b10'

def test_decimal_to_binary_iterative_positive_boundary():
    """Test the iterative conversion for a small positive number (2), checking the binary output."""
    # FIX: Test a small positive number to ensure the loop and joining logic works correctly.
    assert decimal_to_binary_iterative(2) == '0b10'

def test_decimal_to_binary_iterative_larger_positive():
    """Test the iterative conversion for a larger positive integer (35), checking the binary output."""
    # FIX: Test a medium-sized positive number to ensure the iterative process handles multiple bits correctly.
    assert decimal_to_binary_iterative(35) == '0b100011'

def test_decimal_to_binary_iterative_float_raises_type_error():
    """Test that decimal_to_binary_iterative raises TypeError when given a float, as per doctest."""
    # FIX: Explicitly test the float input path that should raise an error.
    with pytest.raises(TypeError, match="'float' object cannot be interpreted as an integer"):
        decimal_to_binary_iterative(16.16)

def test_decimal_to_binary_iterative_string_raises_type_error():
    """Test that decimal_to_binary_iterative raises TypeError when given a string, as per doctest."""
    # FIX: Explicitly test the string input path that should raise an error.
    with pytest.raises(TypeError, match="'str' object cannot be interpreted as an integer"):
        decimal_to_binary_iterative('0xfffff')

def test_decimal_to_binary_recursive_helper_large_positive():
    """Test the recursive helper with a large positive integer (1000) to verify the recursive logic."""
    # FIX: Test the recursive helper with a large number to ensure the recursion depth and division/mod operations are correct.
    assert decimal_to_binary_recursive_helper(1000) == '1111101000'

def test_decimal_to_binary_recursive_helper_string_input():
    """Test the recursive helper when given a string representation of an integer ('72'), verifying successful conversion."""
    # FIX: Test the recursive helper with a string input, as shown in the doctest.
    assert decimal_to_binary_recursive_helper("72") == '1001000'

def test_decimal_to_binary_recursive_helper_zero_and_one():
    """Test the recursive helper for base cases 0 and 1."""
    # FIX: Test the base cases (0 and 1) explicitly, as they are handled by an early exit.
    assert decimal_to_binary_recursive_helper(0) == '0'
    assert decimal_to_binary_recursive_helper(1) == '1'

def test_decimal_to_binary_recursive_raises_value_error_on_non_integer_string():
    """Test that decimal_to_binary_recursive raises ValueError when the input string is not numeric."""
    # FIX: Test the branch where input is a non-numeric string, as per doctest.
    with pytest.raises(ValueError, match="Input value is not an integer"):
        decimal_to_binary_recursive("forty")

def test_decimal_to_binary_recursive_raises_value_error_on_float():
    """Test that decimal_to_binary_recursive raises ValueError when the input is a float, as per doctest."""
    # FIX: Test the branch where input is a float, which