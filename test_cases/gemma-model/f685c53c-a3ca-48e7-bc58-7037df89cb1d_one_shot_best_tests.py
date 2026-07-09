import pytest
import cmath
import math
from source_module import apparent_power

def test_apparent_power_zero_phase_shift():
    """Test apparent power when voltage and current are in phase (0 degree shift)."""
    expected = (500+0j)
    result = apparent_power(100, 5, 0, 0)
    assert result == expected

def test_apparent_power_voltage_90_degrees_lead():
    """Test apparent power when voltage leads current by 90 degrees."""
    expected = (3.061616997868383e-14+500j)
    result = apparent_power(100, 5, 90, 0)
    # Use pytest.approx for floating point comparisons, although the expected value is provided
    assert result == expected

def test_apparent_power_complex_angle_shift():
    """Test apparent power with non-zero, complex angle shifts."""
    # Known correct value: apparent_power(100, 5, -45, -60)
    expected = (-129.40952255126027-482.9629131445341j)
    result = apparent_power(100, 5, -45, -60)
    assert result == expected

def test_apparent_power_large_values():
    """Test apparent power with larger voltage and current values."""
    # Known correct value: apparent_power(200, 10, -30, -90)
    expected = (-999.9999999999998-1732.0508075688776j)
    result = apparent_power(200, 10, -30, -90)
    assert result == expected

def test_apparent_power_zero_voltage():
    """Test apparent power when voltage is zero."""
    # If voltage is 0, the result should be 0 + 0j
    result = apparent_power(0, 10, 45, 0)
    assert result == 0j

def test_apparent_power_zero_current():
    """Test apparent power when current is zero."""
    # If current is 0, the result should be 0 + 0j
    result = apparent_power(100, 0, 45, 0)
    assert result == 0j

def test_apparent_power_zero_angles():
    """Test apparent power when both angles are zero."""
    # This is equivalent to test_apparent_power_zero_phase_shift but explicitly checks 0, 0
    expected = (500+0j)
    result = apparent_power(100, 5, 0, 0)
    assert result == expected

def test_apparent_power_negative_voltage_and_current():
    """Test apparent power with negative voltage and current magnitudes."""
    # Test with negative inputs, expecting the complex multiplication to handle it correctly
    # voltage = -100, current = -5, angles = 0, 0
    # rect(-100, 0) = -100 + 0j
    # rect(-5, 0) = -5 + 0j
    # Product = (-100) * (-5) = 500
    expected = (500+0j)
    result = apparent_power(-100, -5, 0, 0)
    assert result == expected