import pytest
from source_module import decimal_to_fraction

def test_decimal_to_fraction_integer_input():
    """Test conversion for integer inputs (float or str representation of integer)."""
    assert decimal_to_fraction(2) == (2, 1)
    assert decimal_to_fraction("67") == (67, 1)
    assert decimal_to_fraction(89.0) == (89, 1)

def test_decimal_to_fraction_zero():
    """Test conversion for zero."""
    assert decimal_to_fraction(0) == (0, 1)

def test_decimal_to_fraction_negative_float():
    """Test conversion for negative float values."""
    assert decimal_to_fraction(-2.5) == (-5, 2)

def test_decimal_to_fraction_simple_decimal():
    """Test conversion for simple decimal fractions like 1.5."""
    assert decimal_to_fraction(1.5) == (3, 2)

def test_decimal_to_fraction_string_with_integer_part():
    """Test conversion for string inputs representing integers."""
    assert decimal_to_fraction("45.0") == (45, 1)

def test_decimal_to_fraction_string_with_fractional_part():
    """Test conversion for string inputs with fractional parts."""
    assert decimal_to_fraction("6.25") == (25, 4)
    assert decimal_to_fraction("0.500") == (1, 2)

def test_decimal_to_fraction_small_decimal():
    """Test conversion for small decimal values like 0.125."""
    assert decimal_to_fraction(0.125) == (1, 8)

def test_decimal_to_fraction_large_decimal():
    """Test conversion for large decimal values."""
    assert decimal_to_fraction(1000000.25) == (4000001, 4)

def test_decimal_to_fraction_repeating_decimal_approximation():
    """Test conversion for repeating decimals approximated by floats (1.3333)."""
    # Based on the known correct value from doctest
    assert decimal_to_fraction(1.3333) == (13333, 10000)

def test_decimal_to_fraction_scientific_notation_string():
    """Test conversion for scientific notation strings."""
    # Based on the known correct value from doctest: "1.23e2" is 123.0
    assert decimal_to_fraction("1.23e2") == (123, 1)

def test_decimal_to_fraction_invalid_string_raises_value_error():
    """Test that non-numeric strings raise a ValueError."""
    with pytest.raises(ValueError, match="Please enter a valid number"):
        decimal_to_fraction("78td")

def test_decimal_to_fraction_invalid_float_raises_value_error():
    """Test that non-convertible float-like inputs (if any, though float() is quite permissive) raise ValueError."""
    # Testing a string that cannot be parsed as a float
    with pytest.raises(ValueError, match="Please enter a valid number"):
        decimal_to_fraction("abc")