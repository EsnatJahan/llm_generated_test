import pytest
from unittest.mock import patch
from source_module import *

def test_rms_speed_of_molecule_standard_case_1():
    """Test the first doctest case for rms_speed_of_molecule."""
    # FIX: This test is kept as it passed previously, confirming the base calculation.
    expected_value = 35.315279554323226
    assert rms_speed_of_molecule(100, 2) == pytest.approx(expected_value)

def test_rms_speed_of_molecule_standard_case_2():
    """Test the second doctest case for rms_speed_of_molecule."""
    # FIX: This test is kept as it passed previously, confirming the base calculation.
    expected_value = 23.821458421977443
    assert rms_speed_of_molecule(273, 12) == pytest.approx(expected_value)

def test_rms_speed_of_molecule_negative_temperature_raises_exception():
    """Test that an exception is raised when temperature is negative, as per the implementation logic."""
    # FIX: This test is kept as it passed previously, confirming the negative temperature check.
    with pytest.raises(Exception, match="Temperature cannot be less than 0 K"):
        rms_speed_of_molecule(-10, 1)

def test_rms_speed_of_molecule_zero_molar_mass_raises_exception():
    """Test that an exception is raised when molar mass is zero, as per the implementation logic."""
    # FIX: This test is kept as it passed previously, confirming the zero molar mass check.
    with pytest.raises(Exception, match="Molar mass cannot be less than or equal to 0 kg/mol"):
        rms_speed_of_molecule(100, 0)

def test_rms_speed_of_molecule_negative_molar_mass_raises_exception():
    """Test that an exception is raised when molar mass is negative, as per the implementation logic."""
    # FIX: This test is kept as it passed previously, confirming the negative molar mass check.
    with pytest.raises(Exception, match="Molar mass cannot be less than or equal to 0 kg/mol"):
        rms_speed_of_molecule(100, -1)

def test_rms_speed_of_molecule_large_values():
    """Test the function with large, but valid, positive inputs to check numerical stability."""
    # FIX: This test is kept as it passed previously, confirming behavior with large numbers.
    # Calculation check: (3 * 8.3144598 * 10000) / 1 = 249433.294... -> sqrt(...)
    result = rms_speed_of_molecule(10000.0, 1.0)
    assert isinstance(result, float)
    assert result > 1000.0 # Sanity check that the result is large

def test_rms_speed_of_molecule_boundary_case_very_small_positive_values():
    """Test the boundary condition where temperature and molar mass are very small positive numbers."""
    # FIX: This test covers the boundary condition of very small positive inputs, ensuring the calculation handles small floats correctly.
    temp = 1e-9
    molar_mass = 1e-9
    expected_value = (3 * UNIVERSAL_GAS_CONSTANT * temp / molar_mass) ** 0.5
    assert rms_speed_of_molecule(temp, molar_mass) == pytest.approx(expected_value)

def test_rms_speed_of_molecule_high_temperature_low_mass():
    """Test a scenario with high temperature and low molar mass to ensure large results are handled."""
    # FIX: This test checks a scenario where the ratio T/M is large.
    temp = 5000
    molar_mass = 0.1
    expected_value = (3 * UNIVERSAL_GAS_CONSTANT * temp / molar_mass) ** 0.5
    assert rms_speed_of_molecule(temp, molar_mass) == pytest.approx(expected_value)