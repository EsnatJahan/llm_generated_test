import pytest
import cmath
import math
from source_module import apparent_power

def test_apparent_power_zero_phase_shift():
    """Test case for zero phase shift (voltage_angle=0, current_angle=0)."""
    # Reference: >>> apparent_power(100, 5, 0, 0) -> (500+0j)
    expected = complex(500, 0)
    result = apparent_power(100, 5, 0, 0)
    assert result == expected

def test_apparent_power_voltage_90_deg_shift():
    """Test case for voltage leading current by 90 degrees."""
    # Reference: >>> apparent_power(100, 5, 90, 0) -> (3.061616997868383e-14+500j)
    expected = complex(3.061616997868383e-14, 500)
    result = apparent_power(100, 5, 90, 0)
    assert result == expected

def test_apparent_power_complex_angle_shift():
    """Test case for voltage at -45 deg and current at -60 deg."""
    # Reference: >>> apparent_power(100, 5, -45, -60) -> (-129.40952255126027-482.9629131445341j)
    expected = complex(-129.40952255126027, -482.9629131445341)
    result = apparent_power(100, 5, -45, -60)
    assert result == expected

def test_apparent_power_large_values_negative_result():
    """Test case with larger inputs resulting in a negative real and imaginary part."""
    # Reference: >>> apparent_power(200, 10, -30, -90) -> (-999.9999999999998-1732.0508075688776j)
    expected = complex(-999.9999999999998, -1732.0508075688776)
    result = apparent_power(200, 10, -30, -90)
    assert result == expected

def test_apparent_power_zero_voltage():
    """Test case where voltage is zero, apparent power should be zero."""
    expected = complex(0, 0)
    result = apparent_power(0, 10, 45, 0)
    assert result == expected

def test_apparent_power_zero_current():
    """Test case where current is zero, apparent power should be zero."""
    expected = complex(0, 0)
    result = apparent_power(100, 0, 0, 0)
    assert result == expected

def test_apparent_power_large_angle_inputs():
    """Test case with large angle inputs to ensure radian conversion handles them."""
    # Test with 180 degrees for both, which should result in a large negative real part
    # V=100, I=1, angle=180, angle=180
    # V_rect = -100 + 0j
    # I_rect = -1 + 0j
    # Result = 100
    expected = complex(100, 0)
    result = apparent_power(100, 1, 180, 180)
    assert result == expected

def test_apparent_power_negative_voltage_and_current():
    """Test case involving negative voltage and current magnitudes."""
    # V=-100, I=-5, angle=0, angle=0
    # V_rect = -100 + 0j
    # I_rect = -5 + 0j
    # Result = 500
    expected = complex(500, 0)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import apparent_power
import cmath
import math

def test_apparent_power_doc_example_1():
    """Test case based on the first doctest example: apparent_power(100, 5, 0, 0) -> (500+0j)"""
    # FIX: Re-testing the first doctest example to ensure correctness and coverage.
    result = apparent_power(100, 5, 0, 0)
    expected = 500 + 0j
    assert result == expected

def test_apparent_power_doc_example_2():
    """Test case based on the second doctest example: apparent_power(100, 5, 90, 0) -> (3.061616997868383e-14+500j)"""
    # FIX: Re-testing the second doctest example which involves angle conversion.
    result = apparent_power(100, 5, 90, 0)
    expected = 3.061616997868383e-14 + 500j
    # Using pytest.approx for floating point comparison due to the expected value format
    assert result == pytest.approx(expected)

def test_apparent_power_doc_example_3():
    """Test case based on the third doctest example: apparent_power(100, 5, -45, -60) -> (-129.40952255126027-482.9629131445341j)"""
    # FIX: Re-testing the third complex example involving multiple non-zero angles.
    result = apparent_power(100, 5, -45, -60)
    expected = -129.40952255126027 - 482.9629131445341j
    assert result == pytest.approx(expected)

def test_apparent_power_doc_example_4():
    """Test case based on the fourth doctest example: apparent_power(200, 10, -30, -90) -> (-999.9999999999998-1732.0508075688776j)"""
    # FIX: Re-testing the fourth complex example with larger inputs.
    result = apparent_power(200, 10, -30, -90)
    expected = -999.9999999999998 - 1732.0508075688776j
    assert result == pytest.approx(expected)

def test_apparent_power_zero_voltage():
    """Test case for edge case: zero voltage input. Apparent power should be zero."""
    # FIX: Testing the case where voltage is zero, which should result in zero apparent power.
    result = apparent_power(0.0, 5.0, 30, 45)
    expected = 0.0 + 0j
    assert result == expected

def test_apparent_power_zero_current():
    """Test case for edge case: zero current input. Apparent power should be zero."""
    # FIX: Testing the case where current is zero, which should result in zero apparent power.
    result = apparent_power(100.0, 0.0, 30, 45)
    expected = 0.0 + 0j
    assert result == expected

def test_apparent_power_zero_angle_shift():
    """Test case for edge case: both angles are zero (no phase shift). Should match simple power calculation."""
    # FIX: Testing the case where both angles are 0, ensuring math.radians(0) is handled correctly.
    result = apparent_power(100.0, 5.0, 0.0, 0.0)
    expected = 500.0 + 0j
    assert result == pytest.approx(expected)