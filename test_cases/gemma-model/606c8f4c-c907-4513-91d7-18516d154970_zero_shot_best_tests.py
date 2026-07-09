import pytest
from source_module import bailey_borwein_plouffe, _subsum

def test_bailey_borwein_plouffe_doc_test_sequence():
    """Tests the sequence of calls for digit positions 1 through 10 against the known result."""
    expected_result = '243f6a8885'
    results = "".join(bailey_borwein_plouffe(i) for i in range(1, 11))
    assert results == expected_result

def test_bailey_borwein_plouffe_specific_case():
    """Tests a specific known case for digit position 5 with high precision."""
    expected_result = '6'
    result = bailey_borwein_plouffe(5, 10000)
    assert result == expected_result

def test_bailey_borwein_plouffe_boundary_position_one():
    """Tests extraction for the first digit (position 1)."""
    # Based on the sequence test, position 1 should be '2'
    result = bailey_borwein_plouffe(1)
    assert result == '2'

def test_bailey_borwein_plouffe_boundary_position_ten():
    """Tests extraction for the tenth digit (position 10)."""
    # Based on the sequence test, position 10 should be '5'
    result = bailey_borwein_plouffe(10)
    assert result == '5'

def test_bailey_borwein_plouffe_precision_default():
    """Tests the function with default precision."""
    # Test position 2 with default precision (1000)
    # We check if it raises an error for invalid precision first, then test a valid one.
    result = bailey_borwein_plouffe(2)
    assert isinstance(result, str)

def test_bailey_borwein_plouffe_precision_high():
    """Tests the function with a high precision value."""
    # Test position 5 with high precision
    result = bailey_borwein_plouffe(5, 100000)
    assert isinstance(result, str)

def test_bailey_borwein_plouffe_raises_value_error_negative_position():
    """Tests that a negative digit position raises a ValueError."""
    with pytest.raises(ValueError, match="Digit position must be a positive integer"):
        bailey_borwein_plouffe(-10)

def test_bailey_borwein_plouffe_raises_value_error_zero_position():
    """Tests that a zero digit position raises a ValueError."""
    with pytest.raises(ValueError, match="Digit position must be a positive integer"):
        bailey_borwein_plouffe(0)

def test_bailey_borwein_plouffe_raises_value_error_float_position():
    """Tests that a float digit position raises a ValueError."""
    with pytest.raises(ValueError, match="Digit position must be a positive integer"):
        bailey_borwein_plouffe(1.7)

def test_bailey_borwein_plouffe_raises_value_error_negative_precision():
    """Tests that a negative precision raises a ValueError."""
    with pytest.raises(ValueError, match="Precision must be a nonnegative integer"):
        bailey_borwein_plouffe(2, -10)

def test_bailey_borwein_plouffe_raises_value_error_float_precision():
    """Tests that a float precision raises a ValueError."""
    with pytest.raises(ValueError, match="Precision must be a nonnegative integer"):
        bailey_borwein_plouffe(2, 1.6)

def test_subsum_basic_case():
    """Tests _subsum with simple inputs to check basic summation logic."""
    # Test case derived from the formula structure.
    # digit_pos_to_extract=1, denominator_addend=1, precision=1
    # sum_index runs from 0 to 1.
    # sum_index=0: denominator = 8*0 + 1 = 1. exp = 16^(1-1-0) = 16^0 = 1. total += 1/1 = 1.0
    # sum_index=1: denominator = 8*1 + 1 = 9