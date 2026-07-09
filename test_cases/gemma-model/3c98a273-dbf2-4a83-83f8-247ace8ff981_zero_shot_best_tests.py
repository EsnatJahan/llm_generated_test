import pytest
from source_module import decimal_to_fraction

def test_decimal_to_fraction_integer_float() -> None:
    """Test conversion for simple integers and floats."""
    # Based on doctest: decimal_to_fraction(2) -> (2, 1)
    assert decimal_to_fraction(2) == (2, 1)
    # Based on doctest: decimal_to_fraction(89.) -> (89, 1)
    assert decimal_to_fraction(89.0) == (89, 1)

def test_decimal_to_fraction_string_integers() -> None:
    """Test conversion for string representations of integers."""
    # Based on doctest: decimal_to_fraction("67") -> (67, 1)
    assert decimal_to_fraction("67") == (67, 1)

def test_decimal_to_fraction_string_with_zero_fractional_part() -> None:
    """Test conversion for string representations ending in .0."""
    # Based on doctest: decimal_to_fraction("45.0") -> (45, 1)
    assert decimal_to_fraction("45.0") == (45, 1)

def test_decimal_to_fraction_float_with_fractional_part() -> None:
    """Test conversion for simple floats resulting in small fractions."""
    # Based on doctest: decimal_to_fraction(1.5) -> (3, 2)
    assert decimal_to_fraction(1.5) == (3, 2)

def test_decimal_to_fraction_string_with_decimal_fraction() -> None:
    """Test conversion for string representations of decimals."""
    # Based on doctest: decimal_to_fraction("6.25") -> (25, 4)
    assert decimal_to_fraction("6.25") == (25, 4)
    # Based on doctest: decimal_to_fraction("0.500") -> (1, 2)
    assert decimal_to_fraction("0.500") == (1, 2)

def test_decimal_to_fraction_zero() -> None:
    """Test conversion for zero."""
    # Based on doctest: decimal_to_fraction(0) -> (0, 1)
    assert decimal_to_fraction(0) == (0, 1)

def test_decimal_to_fraction_negative_float() -> None:
    """Test conversion for negative floats."""
    # Based on doctest: decimal_to_fraction(-2.5) -> (-5, 2)
    assert decimal_to_fraction(-2.5) == (-5, 2)

def test_decimal_to_fraction_small_decimal() -> None:
    """Test conversion for small decimal values."""
    # Based on doctest: decimal_to_fraction(0.125) -> (1, 8)
    assert decimal_to_fraction(0.125) == (1, 8)

def test_decimal_to_fraction_large_number() -> None:
    """Test conversion for large numbers with fractional parts."""
    # Based on doctest: decimal_to_fraction(1000000.25) -> (4000001, 4)
    assert decimal_to_fraction(1000000.25) == (4000001, 4)

def test_decimal_to_fraction_repeating_decimal_approximation() -> None:
    """Test conversion for repeating decimals approximated by float (1.3333)."""
    # Based on doctest: decimal_to_fraction(1.3333) -> (13333, 10000)
    # Note: This tests how the implementation handles the float representation of 1.3333
    assert decimal_to_fraction(1.3333) == (13333, 10000)

def test_decimal_to_fraction_scientific_notation_string() -> None:
    """Test conversion for scientific notation strings."""
    # Based on doctest: decimal_to_fraction("1.23e2") -> (123, 1)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import decimal_to_fraction

def test_decimal_to_fraction_edge_case_zero():
    """
    FIX: Testing the explicit case for decimal_to_fraction(0) to ensure it returns (0, 1).
    This covers the branch where fractional_part == 0.
    """
    assert decimal_to_fraction(0) == (0, 1)

def test_decimal_to_fraction_negative_float():
    """
    Testing a negative float input to ensure correct handling of signs and fraction calculation.
    This covers the general path for negative numbers.
    """
    # Based on docstring: decimal_to_fraction(-2.5) -> (-5, 2)
    assert decimal_to_fraction(-2.5) == (-5, 2)

def test_decimal_to_fraction_string_with_decimal_fraction():
    """
    Testing a string input that results in a non-terminating or complex fraction,
    specifically "6.25" which should yield (25, 4).
    This tests the logic for calculating the fraction when the fractional part is non-zero.
    """
    # Based on docstring: decimal_to_fraction("6.25") -> (25, 4)
    assert decimal_to_fraction("6.25") == (25, 4)

def test_decimal_to_fraction_large_number_with_fractional_part():
    """
    Testing a large number with a fractional part to ensure the scaling and GCD logic works correctly.
    This tests the path where the fractional part is not zero and requires simplification.
    """
    # Based on docstring: decimal_to_fraction(1000000.25) -> (4000001, 4)
    assert decimal_to_fraction(1000000.25) == (4000001, 4)

def test_decimal_to_fraction_repeating_decimal_approximation():
    """
    Testing a repeating decimal approximation like 1.3333 to ensure the scaling logic handles
    the provided float precision correctly, matching the docstring expectation.
    """
    # Based on docstring: decimal_to_fraction(1.3333) -> (13333, 10000)
    assert decimal_to_fraction(1.3333) == (13333, 10000)

def test_decimal_to_fraction_scientific_notation_string():
    """
    Testing a string input in scientific notation, like "1.23e2" which should be treated as 123.0.
    This tests the float conversion path for strings.
    """
    # Based on docstring: decimal_to_fraction("1.23e2") -> (123, 1)
    assert decimal_to_fraction("1.23e2") == (123, 1)

def test_decimal_to_fraction_string_with_zero_fractional_part_via_string():
    """
    Testing a string input that represents an integer (e.g., "67") to ensure it returns (N, 1).
    This tests the path where fractional_part == 0 after conversion.
    """
    # Based on docstring: decimal_to_fraction("67") -> (67, 1)
    assert decimal_to_fraction("67") == (67, 1)

def test_decimal_to_fraction_string_with_trailing_zero():
    """
    Testing a string input like "45.0" to ensure it correctly simplifies to an integer fraction (N, 1).
    This tests the path where fractional_part == 0 after conversion.
    """
    # Based on docstring: decimal_to_fraction("45.0") -> (45, 1)
    assert decimal_to_fraction("45.0") == (45, 1)

def test_decimal_to_fraction_invalid_string_raises_value_error():
    """
    Testing that providing an invalid string input raises the expected ValueError.
    This tests the initial try-except block for float conversion failure.
    """