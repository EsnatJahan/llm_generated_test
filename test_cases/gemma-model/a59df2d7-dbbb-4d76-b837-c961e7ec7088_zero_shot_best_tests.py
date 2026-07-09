import pytest
import math
from source_module import real_power, reactive_power

def test_real_power_normal_positive_factor():
    """Test real_power calculation with positive power factor."""
    # Based on doctest: real_power(100, 0.9) == 90.0
    assert real_power(100.0, 0.9) == 90.0

def test_real_power_zero_apparent_power():
    """Test real_power when apparent power is zero."""
    # Based on doctest: real_power(0, 0.8) == 0.0
    assert real_power(0.0, 0.8) == 0.0

def test_real_power_negative_power_factor():
    """Test real_power calculation with a negative power factor."""
    # Based on doctest: real_power(100, -0.9) == -90.0
    assert real_power(100.0, -0.9) == -90.0

def test_real_power_power_factor_one():
    """Test real_power when power factor is 1 (purely real power)."""
    # Expected: apparent_power * 1
    assert real_power(50.0, 1.0) == 50.0

def test_real_power_power_factor_minus_one():
    """Test real_power when power factor is -1 (purely reactive power, real power is 0)."""
    # Expected: apparent_power * -1
    assert real_power(75.0, -1.0) == -75.0

def test_real_power_boundary_factor_one():
    """Test real_power at the boundary power factor of 1."""
    assert real_power(10.0, 1.0) == 10.0

def test_real_power_boundary_factor_minus_one():
    """Test real_power at the boundary power factor of -1."""
    assert real_power(10.0, -1.0) == -10.0

def test_real_power_invalid_factor_too_high():
    """Test real_power raises ValueError for power_factor > 1."""
    with pytest.raises(ValueError, match="power_factor must be a valid float value between -1 and 1."):
        real_power(100.0, 1.0001)

def test_real_power_invalid_factor_too_low():
    """Test real_power raises ValueError for power_factor < -1."""
    with pytest.raises(ValueError, match="power_factor must be a valid float value between -1 and 1."):
        real_power(100.0, -1.0001)

def test_real_power_invalid_type_string():
    """Test real_power raises ValueError for non-numeric power_factor type (string)."""
    with pytest.raises(ValueError, match="power_factor must be a valid float value between -1 and 1."):
        real_power(100.0, "0.9")

def test_real_power_invalid_type_none():
    """Test real_power raises ValueError for None power_factor type."""
    with pytest.raises(ValueError, match="power_factor must be a valid float value between -1 and 1."):
        real_power(100.0, None)

def test_reactive_power_normal_positive_factor():
    """Test reactive_power calculation with a positive power factor."""
    # Based on doctest: reactive_power(100, 0.9) == 43.58898943540673
    expected = 43.58898943540673
    assert reactive_power(100.0, 0.9) == pytest.approx(expected)

def test_reactive_power_zero_apparent_power():
    """Test reactive_power when apparent power is zero."""
    # Based on doctest: reactive_power(0, 0.8) == 0.0
    assert reactive_power(0.0, 0.8) == 0.0

# --- New tests from Iteration 2 ---
import math
import pytest
from unittest.mock import patch
from source_module import real_power, reactive_power

def test_real_power_raises_value_error_for_out_of_bounds_positive_factor():
    # FIX: Test the branch where power_factor > 1, which should raise a ValueError.
    with pytest.raises(ValueError, match="power_factor must be a valid float value between -1 and 1."):
        real_power(100, 1.0001)

def test_real_power_raises_value_error_for_out_of_bounds_negative_factor():
    # FIX: Test the branch where power_factor < -1, which should raise a ValueError.
    with pytest.raises(ValueError, match="power_factor must be a valid float value between -1 and 1."):
        real_power(100, -1.0001)

def test_real_power_raises_value_error_for_non_numeric_input():
    # FIX: Test the branch where power_factor is not an int or float, which should raise a ValueError.
    with pytest.raises(ValueError, match="power_factor must be a valid float value between -1 and 1."):
        real_power(100, "invalid")

def test_reactive_power_raises_value_error_for_out_of_bounds_positive_factor():
    # FIX: Test the branch where power_factor > 1 for reactive_power, which should raise a ValueError.
    with pytest.raises(ValueError, match="power_factor must be a valid float value between -1 and 1."):
        reactive_power(100, 1.0001)

def test_reactive_power_raises_value_error_for_out_of_bounds_negative_factor():
    # FIX: Test the branch where power_factor < -1 for reactive_power, which should raise a ValueError.
    with pytest.raises(ValueError, match="power_factor must be a valid float value between -1 and 1."):
        reactive_power(100, -1.0001)

def test_reactive_power_raises_value_error_for_non_numeric_input():
    # FIX: Test the branch where power_factor is not an int or float for reactive_power, which should raise a ValueError.
    with pytest.raises(ValueError, match="power_factor must be a valid float value between -1 and 1."):
        reactive_power(100, [0.9])

def test_real_power_edge_case_zero_apparent_power():
    # FIX: Although likely covered, explicitly test the zero apparent power case to ensure the multiplication works correctly.
    assert real_power(0, 0.8) == 0.0

def test_real_power_edge_case_power_factor_one():
    # FIX: Explicitly test power_factor = 1.0, which should return apparent_power * 1.0.
    assert real_power(50, 1.0) == 50.0

def test_real_power_edge_case_power_factor_minus_one():
    # FIX: Explicitly test power_factor = -1.0, which should return apparent_power * -1.0.
    assert real_power(50, -1.0) == -50.0

def test_reactive_power_edge_case_zero_apparent_power():
    # FIX: Although likely covered, explicitly test the zero apparent power case to ensure the multiplication works correctly.
    assert reactive_power(0, 0.8) == 0.0

def test_reactive_power_edge_case_power_factor_zero():
    # FIX: Test power_factor = 0.0. The formula is apparent_power * sqrt(1 - 0^2) = apparent_power * 1.0.
    # Based on the formula, reactive_power(100, 0) should be 100 * sqrt(1 - 0) = 100.0
    assert reactive_power(100, 0.0) == 100.0

def test_reactive_power_example_from_docs_positive_factor():
    # FIX: Verify the documented example for positive power factor.
    expected = 43.5889894354067