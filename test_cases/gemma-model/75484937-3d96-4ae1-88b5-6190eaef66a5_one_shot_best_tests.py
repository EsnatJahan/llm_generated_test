import pytest
import re
from source_module import is_valid_coordinates_0, is_valid_coordinates_1, is_valid_coordinates_regular_expression

def test_is_valid_coordinates_0_valid_standard_format():
    """Test is_valid_coordinates_0 with a standard valid coordinate format."""
    # Example from description: "23.32353342, -32.543534534"
    valid_coord = "23.32353342, -32.543534534"
    assert is_valid_coordinates_0(valid_coord) is True

def test_is_valid_coordinates_0_valid_with_space_after_comma():
    """Test is_valid_coordinates_0 with a valid format including space after comma."""
    # Example from description: "23, 25"
    valid_coord = "23, 25"
    assert is_valid_coordinates_0(valid_coord) is True

def test_is_valid_coordinates_0_valid_with_negative_lat():
    """Test is_valid_coordinates_0 with a valid coordinate having a negative latitude."""
    valid_coord = "-23.0, 10.0"
    assert is_valid_coordinates_0(valid_coord) is True

def test_is_valid_coordinates_0_valid_with_negative_lng():
    """Test is_valid_coordinates_0 with a valid coordinate having a negative longitude."""
    valid_coord = "10.0, -180.0"
    assert is_valid_coordinates_0(valid_coord) is True

def test_is_valid_coordinates_0_invalid_space_before_minus():
    """Test is_valid_coordinates_0 fails when there is a space between '-' and digit (invalid)."""
    invalid_coord = "23.234, - 23.4234"
    assert is_valid_coordinates_0(invalid_coord) is False

def test_is_valid_coordinates_0_invalid_too_many_parts():
    """Test is_valid_coordinates_0 fails when there are more than two comma-separated parts."""
    invalid_coord = "6.325624, 43.34345.345"
    assert is_valid_coordinates_0(invalid_coord) is False

def test_is_valid_coordinates_0_invalid_non_numeric_chars():
    """Test is_valid_coordinates_0 fails when coordinates contain invalid characters."""
    invalid_coord = "N23.43345, E32.6457"
    assert is_valid_coordinates_0(invalid_coord) is False

def test_is_valid_coordinates_0_invalid_non_numeric_parts():
    """Test is_valid_coordinates_0 fails when parts cannot be converted to float."""
    invalid_coord = "0, 1,2"
    assert is_valid_coordinates_0(invalid_coord) is False

def test_is_valid_coordinates_0_invalid_out_of_bounds_lat():
    """Test is_valid_coordinates_0 fails when latitude is out of bounds (> 90)."""
    invalid_coord = "90.0001, 10.0"
    assert is_valid_coordinates_0(invalid_coord) is False

def test_is_valid_coordinates_0_invalid_out_of_bounds_lng():
    """Test is_valid_coordinates_0 fails when longitude is out of bounds (> 180)."""
    invalid_coord = "10.0, 180.0001"
    assert is_valid_coordinates_0(invalid_coord) is False

def test_is_valid_coordinates_0_invalid_empty_input():
    """Test is_valid_coordinates_0 fails for empty input string."""
    assert is_valid_coordinates_0("") is False

def test_is_valid_coordinates_0_invalid_missing_comma():
    """Test is_valid_coordinates_0 fails when the comma separator is missing."""
    invalid_coord = "23.0 10.0"
    assert is_valid_coordinates_0(invalid_coord) is False

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import is_valid_coordinates_0, is_valid_coordinates_1, is_valid_coordinates_regular_expression

def test_is_valid_coordinates_0_valid_standard_format():
    """Test case for a standard valid coordinate format."""
    # FIX: Testing a standard valid case to ensure basic parsing works.
    assert is_valid_coordinates_0("23.32353342, -32.543534534") is True

def test_is_valid_coordinates_0_valid_with_space_after_comma():
    """Test case for valid coordinates where there is a space after the comma."""
    # FIX: Testing the specific format mentioned in the docstring example.
    assert is_valid_coordinates_0("43.91343345, 143") is True

def test_is_valid_coordinates_0_valid_with_negative_lat():
    """Test case for valid coordinates with a negative latitude."""
    # FIX: Testing the latitude boundary condition with a negative value.
    assert is_valid_coordinates_0("-23.0, 10.0") is True

def test_is_valid_coordinates_0_valid_with_negative_lng():
    """Test case for valid coordinates with a negative longitude."""
    # FIX: Testing the longitude boundary condition with a negative value.
    assert is_valid_coordinates_0("10.0, -180.0") is True

def test_is_valid_coordinates_0_invalid_space_before_minus():
    """Test case for invalid coordinates containing a space before the minus sign (violates rule)."""
    # FIX: Testing the specific invalid case mentioned in the docstring.
    assert is_valid_coordinates_0("23.234, - 23.4234") is False

def test_is_valid_coordinates_0_invalid_too_many_parts():
    """Test case for invalid coordinates containing more than two comma-separated parts."""
    # FIX: Testing the case where split results in more than two elements.
    assert is_valid_coordinates_0("1,2,3") is False

def test_is_valid_coordinates_0_invalid_non_numeric_chars():
    """Test case for invalid coordinates containing characters other than digits, '.', ',', '-', ' '."""
    # FIX: Testing the character validation loop (line 40 in source code).
    assert is_valid_coordinates_0("N23.43345, E32.6457") is False

def test_is_valid_coordinates_0_invalid_empty_string():
    """Test case for an empty input string."""
    # FIX: Edge case test for empty input.
    assert is_valid_coordinates_0("") is False

def test_is_valid_coordinates_0_invalid_missing_comma():
    """Test case for input missing the comma separator."""
    # FIX: Edge case test for missing separator.
    assert is_valid_coordinates_0("23.0 10.0") is False

def test_is_valid_coordinates_0_invalid_float_conversion():
    """Test case for input where parts cannot be converted to float."""
    # FIX: Testing the exception handling for float conversion (line 42 in source code).
    assert is_valid_coordinates_0("abc, 10.0") is False

def test_is_valid_coordinates_0_invalid_latitude_out_of_bounds():
    """Test case for latitude outside the [-90, 90] range."""
    # FIX: Testing the latitude boundary condition failure.
    assert is_valid_coordinates_0("90.1, 10.0") is False
    assert is_valid_coordinates_0("-90.00000000000001, 10.0") is False

def test_is_valid_coordinates_0_invalid_longitude_out_of_bounds():
    """Test case for longitude outside the [-180, 180] range."""
    # FIX: Testing the longitude boundary condition failure.
    assert is_valid_coordinates_0("10.0, 180.00000000000001") is False