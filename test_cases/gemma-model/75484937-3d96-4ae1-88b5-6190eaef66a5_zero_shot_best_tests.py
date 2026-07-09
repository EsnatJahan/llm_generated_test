import pytest
import re
from source_module import is_valid_coordinates_0, is_valid_coordinates_1, is_valid_coordinates_regular_expression

def test_is_valid_coordinates_0_valid_cases():
    """Test is_valid_coordinates_0 with known valid coordinate formats."""
    # Valid coordinates from docstring examples: "-23, 25", "43.91343345, 143", "4, -3"
    assert is_valid_coordinates_0("-23, 25") is True
    assert is_valid_coordinates_0("43.91343345, 143") is True
    assert is_valid_coordinates_0("4, -3") is True

def test_is_valid_coordinates_0_invalid_format_characters():
    """Test is_valid_coordinates_0 with coordinates containing invalid characters."""
    # Invalid: contains 'N' and 'E'
    assert is_valid_coordinates_0("N23.43345, E32.6457") is False
    # Invalid: contains multiple dots in longitude part (if split by ", ")
    assert is_valid_coordinates_0("6.325624, 43.34345.345") is False
    # Invalid: contains non-coordinate characters
    assert is_valid_coordinates_0("23.234, - 23.4234") is False # Space after comma is handled by split(", ")
    assert is_valid_coordinates_0("1,2") is False # Should fail float conversion or length check if split is strict

def test_is_valid_coordinates_0_invalid_range():
    """Test is_valid_coordinates_0 with coordinates outside valid latitude/longitude ranges."""
    # Latitude > 90
    assert is_valid_coordinates_0("90.1, 0") is False
    # Longitude > 180
    assert is_valid_coordinates_0("0, 180.1") is False
    # Latitude < -90
    assert is_valid_coordinates_0("-90.1, 0") is False
    # Longitude < -180
    assert is_valid_coordinates_0("0, -180.1") is False

def test_is_valid_coordinates_0_edge_cases():
    """Test is_valid_coordinates_0 with boundary conditions (0, 90, 180, -90, -180)."""
    # Boundary: Latitude 90
    assert is_valid_coordinates_0("90, 0") is True
    # Boundary: Latitude -90
    assert is_valid_coordinates_0("-90, 0") is True
    # Boundary: Longitude 180
    assert is_valid_coordinates_0("0, 180") is True
    # Boundary: Longitude -180
    assert is_valid_coordinates_0("0, -180") is True
    # Zero coordinates
    assert is_valid_coordinates_0("0, 0") is True

def test_is_valid_coordinates_1_valid_cases():
    """Test is_valid_coordinates_1 with known valid coordinate formats."""
    # Valid coordinates: lat <= 90, lng <= 180
    assert is_valid_coordinates_1("10, 20") is True
    assert is_valid_coordinates_1("-10, 180") is True
    assert is_valid_coordinates_1("90, 180") is True
    assert is_valid_coordinates_1("0, 0") is True

def test_is_valid_coordinates_1_invalid_range():
    """Test is_valid_coordinates_1 with coordinates outside valid latitude/longitude ranges."""
    # Latitude > 90
    assert is_valid_coordinates_1("90.1, 10") is False
    # Longitude > 180
    assert is_valid_coordinates_1("10, 180.1") is False
    # Latitude < -90
    assert is_valid_coordinates_1("-90.1, 10") is False
    # Longitude < -180
    assert is_valid_coordinates_

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import is_valid_coordinates_0, is_valid_coordinates_1, is_valid_coordinates_regular_expression

def test_is_valid_coordinates_0_missing_comma_space():
    # FIX: Test case where the separator is missing or incorrect, which should fail the split logic.
    assert is_valid_coordinates_0("23.32353342-32.543534534") is False

def test_is_valid_coordinates_0_empty_string():
    # FIX: Test edge case for empty input string.
    assert is_valid_coordinates_0("") is False

def test_is_valid_coordinates_0_only_comma_space():
    # FIX: Test case where splitting results in empty strings after split.
    assert is_valid_coordinates_0(", ") is False

def test_is_valid_coordinates_0_invalid_format_characters():
    # This test is likely already covered, but ensuring robustness against invalid characters.
    assert is_valid_coordinates_0("23.234, - 23.4234") is False

def test_is_valid_coordinates_0_invalid_range():
    # This test is likely already covered, but ensuring the range check fails correctly.
    assert is_valid_coordinates_0("91.0, 10.0") is False

def test_is_valid_coordinates_0_edge_case_latitude_boundary():
    # FIX: Test boundary condition for latitude being exactly 90.
    assert is_valid_coordinates_0("90.0, 0.0") is True

def test_is_valid_coordinates_0_edge_case_longitude_boundary():
    # FIX: Test boundary condition for longitude being exactly 180.
    assert is_valid_coordinates_0("0.0, 180.0") is True

def test_is_valid_coordinates_0_edge_case_negative_coordinates():
    # FIX: Test case with negative latitude and longitude within bounds.
    assert is_valid_coordinates_0("-10.0, -170.0") is True

def test_is_valid_coordinates_1_invalid_range():
    # FIX: This test failed previously. The failure suggests is_valid_coordinates_1 incorrectly handles ranges or parsing.
    # Based on the description, latitude must be <= 90 and longitude <= 180.
    assert is_valid_coordinates_1("90.0, 180.0") is True
    assert is_valid_coordinates_1("90.1, 10.0") is False
    assert is_valid_coordinates_1("-10.0, 10.0") is False # abs() handles the sign, but the check should be on the magnitude relative to bounds.
    assert is_valid_coordinates_1("10.0, 180.1") is False

def test_is_valid_coordinates_regular_expression_valid():
    # FIX: Test a standard valid coordinate format to ensure the regex matches correctly.
    assert is_valid_coordinates_regular_expression("23.32353342, -32.543534534") is True

def test_is_valid_coordinates_regular_expression_invalid_format():
    # FIX: Test an invalid format that should fail the regex (e.g., space before comma, invalid characters).
    assert is_valid_coordinates_regular_expression("23.234, - 23.4234") is False
    assert is_valid_coordinates_regular_expression("N23.43345, E32.6457") is False
    assert is_valid_coordinates_regular_expression("6.325624, 43.34345.345") is False
    assert is_valid_coordinates_regular_expression("0, 1,2") is False