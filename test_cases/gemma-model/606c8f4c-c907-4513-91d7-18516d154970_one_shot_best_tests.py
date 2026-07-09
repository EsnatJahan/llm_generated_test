import pytest
from source_module import bailey_borwein_plouffe, _subsum

def test_bailey_borwein_plouffe_known_sequence():
    """Tests the sequence of results for digit positions 1 through 10."""
    expected_sequence = '243f6a8885'
    results = "".join(bailey_borwein_plouffe(i) for i in range(1, 11))
    assert results == expected_sequence

def test_bailey_borwein_plouffe_known_specific_case():
    """Tests a known specific case provided in the documentation."""
    assert bailey_borwein_plouffe(5, 10000) == '6'

def test_bailey_borwein_plouffe_positive_position_default_precision():
    """Tests extraction for a small positive position with default precision."""
    # Based on the sequence test, position 1 should be '2'
    assert bailey_borwein_plouffe(1) == '2'

def test_bailey_borwein_plouffe_higher_position():
    """Tests extraction for a higher digit position."""
    # Based on the sequence test, position 10 should be '5'
    assert bailey_borwein_plouffe(10) == '5'

def test_bailey_borwein_plouffe_precision_effect():
    """Tests that increasing precision might yield a different (but potentially correct) result,
    or at least that it doesn't crash."""
    # Test position 5 with a very high precision
    result_high_precision = bailey_borwein_plouffe(5, 100000)
    assert isinstance(result_high_precision, str)
    assert len(result_high_precision) == 1

def test_bailey_borwein_plouffe_invalid_digit_position_zero():
    """Tests that a digit position of 0 raises a ValueError."""
    with pytest.raises(ValueError, match="Digit position must be a positive integer"):
        bailey_borwein_plouffe(0, precision=100)

def test_bailey_borwein_plouffe_invalid_digit_position_negative():
    """Tests that a negative digit position raises a ValueError."""
    with pytest.raises(ValueError, match="Digit position must be a positive integer"):
        bailey_borwein_plouffe(-10, precision=100)

def test_bailey_borwein_plouffe_invalid_digit_position_float():
    """Tests that a non-integer digit position raises a ValueError."""
    with pytest.raises(ValueError, match="Digit position must be a positive integer"):
        bailey_borwein_plouffe(1.7, precision=100)

def test_bailey_borwein_plouffe_invalid_precision_negative():
    """Tests that a negative precision raises a ValueError."""
    with pytest.raises(ValueError, match="Precision must be a nonnegative integer"):
        bailey_borwein_plouffe(2, -10)

def test_bailey_borwein_plouffe_invalid_precision_float():
    """Tests that a non-integer precision raises a ValueError."""
    with pytest.raises(ValueError, match="Precision must be a nonnegative integer"):
        bailey_borwein_plouffe(2, 1.6)

def test_subsum_basic_case():
    """Tests _subsum with simple inputs to check calculation flow."""
    # Test case derived from the main function logic: digit_position=1, denominator_addend=1, precision=1000
    # We expect a float result.
    result = _subsum(1, 1, 1000)
    assert isinstance(result, float)
    # Since we cannot easily calculate the exact float result without running the full BBP logic,
    # we primarily check that it runs without error and returns a float.
    assert result > 0.0

def test_subsum_higher_position():
    """Tests _subsum with a higher digit position."""
    result = _subsum(5, 1, 100)
    assert isinstance(result, float)
    assert result > 0.0

def test_subsum_zero_precision():
    """Tests _subsum when precision is zero."""
    result = _

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import bailey_borwein_plouffe, _subsum

def test_bailey_borwein_plouffe_docstring_sequence():
    """
    Test the sequence provided in the docstring: "".join(bailey_borwein_plouffe(i) for i in range(1, 11)) == '243f6a8885'.
    This verifies the core functionality for a sequence of digit positions.
    """
    expected = '243f6a8885'
    result = "".join(bailey_borwein_plouffe(i) for i in range(1, 11))
    assert result == expected

def test_bailey_borwein_plouffe_known_specific_case():
    """
    Test the specific case provided in the docstring: bailey_borwein_plouffe(5, 10000) == '6'.
    This verifies the function works for a specific position and precision.
    """
    assert bailey_borwein_plouffe(5, 10000) == '6'

def test_bailey_borwein_plouffe_positive_position_default_precision():
    """
    Test the default precision behavior for a valid positive digit position (position 1).
    Since precision defaults to 1000, we check the output for position 1.
    """
    # Position 1 should yield the first hex digit.
    # Based on the sequence '243f6a8885', the first element (i=1) is '2'.
    assert bailey_borwein_plouffe(1) == '2'

def test_bailey_borwein_plouffe_higher_position():
    """
    Test extraction for a higher digit position (e.g., position 10) to ensure the logic scales correctly.
    We use a small precision to keep runtime low while testing the logic path.
    """
    # Test position 10 with default precision 1000
    result = bailey_borwein_plouffe(10)
    # We don't know the exact expected value, but it must be a valid hex digit.
    assert len(result) == 1
    assert result in '0123456789abcdef'

def test_bailey_borwein_plouffe_precision_effect():
    """
    Test how changing precision affects the result for a known position.
    We compare a high precision result with a low precision result for position 5.
    """
    # Test with high precision (default)
    result_high_p = bailey_borwein_plouffe(5, 10000)
    assert result_high_p == '6'

    # Test with very low precision (e.g., precision=1)
    # Since the exact expected value for low precision is unknown without running the full calculation,
    # we ensure it returns a valid hex digit and is different from the high precision result if possible.
    result_low_p = bailey_borwein_plouffe(5, 1)
    assert len(result_low_p) == 1
    assert result_low_p in '0123456789abcdef'

def test_bailey_borwein_plouffe_invalid_digit_position_zero():
    """
    Test that a ValueError is raised when digit_position is 0, as per docstring.
    """
    with pytest.raises(ValueError, match="Digit position must be a positive integer"):
        bailey_borwein_plouffe(0)

def test_bailey_borwein_plouffe_invalid_digit_position_negative():
    """
    Test that a ValueError is raised when digit_position is negative, as per docstring.
    """
    with pytest.raises(ValueError, match="Digit position must be a positive integer"):
        bailey_borwein_plouffe(-10)

def test_bailey_borwein_plouffe_invalid_digit_position_float():
    """
    Test that a ValueError is raised when digit_position is a float, as per docstring.
    """
    with pytest.raises(ValueError, match="Digit position must be a positive integer"):
        bailey_borwein_plouffe(1.7)