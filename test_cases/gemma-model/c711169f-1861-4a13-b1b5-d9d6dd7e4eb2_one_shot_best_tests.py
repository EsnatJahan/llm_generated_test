import pytest
from source_module import rms_speed_of_molecule

def test_rms_speed_of_molecule_doc_test_case_1():
    """Tests the function against the first doctest example."""
    expected_value = 35.315279554323226
    result = rms_speed_of_molecule(100, 2)
    assert result == pytest.approx(expected_value)

def test_rms_speed_of_molecule_doc_test_case_2():
    """Tests the function against the second doctest example."""
    expected_value = 23.821458421977443
    result = rms_speed_speed_of_molecule(273, 12)
    assert result == pytest.approx(expected_value)

def test_rms_speed_of_molecule_normal_case():
    """Tests the function with typical positive inputs."""
    temperature = 300.0
    molar_mass = 0.5
    # Expected calculation: (3 * 8.3144598 * 300 / 0.5) ** 0.5 = (14965.9882 / 0.5) ** 0.5 = 29931.9764 ** 0.5 approx 173.01
    expected_value = (3 * 8.3144598 * 300 / 0.5) ** 0.5
    result = rms_speed_of_molecule(temperature, molar_mass)
    assert result == pytest.approx(expected_value)

def test_rms_speed_of_molecule_edge_case_low_temperature():
    """Tests the function with a low, but valid, positive temperature."""
    temperature = 1.0
    molar_mass = 1.0
    expected_value = (3 * 8.3144598 * 1.0 / 1.0) ** 0.5
    result = rms_speed_of_molecule(temperature, molar_mass)
    assert result == pytest.approx(expected_value)

def test_rms_speed_of_molecule_edge_case_zero_molar_mass():
    """Tests the boundary condition where molar_mass is exactly 0, expecting an exception."""
    with pytest.raises(Exception, match="Molar mass cannot be less than or equal to 0 kg/mol"):
        rms_speed_of_molecule(100.0, 0.0)

def test_rms_speed_of_molecule_edge_case_negative_molar_mass():
    """Tests the boundary condition where molar_mass is negative, expecting an exception."""
    with pytest.raises(Exception, match="Molar mass cannot be less than or equal to 0 kg/mol"):
        rms_speed_of_molecule(100.0, -1.0)

def test_rms_speed_of_molecule_edge_case_negative_temperature():
    """Tests the boundary condition where temperature is negative, expecting an exception."""
    with pytest.raises(Exception, match="Temperature cannot be less than 0 K"):
        rms_speed_of_molecule(-10.0, 1.0)

def test_rms_speed_of_molecule_type_checking():
    """Tests that the function returns a float for valid inputs."""
    result = rms_speed_of_molecule(25.0, 1.0)
    assert isinstance(result, float)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import *

def test_rms_speed_of_molecule_doc_test_case_1():
    """Test case derived from the docstring: rms_speed_of_molecule(100, 2) should return 35.315279554323226."""
    expected_value = 35.315279554323226
    result = rms_speed_of_molecule(100, 2)
    assert result == pytest.approx(expected_value)

def test_rms_speed_of_molecule_doc_test_case_2():
    """Test case derived from the docstring: rms_speed_of_molecule(273, 12) should return 23.821458421977443."""
    expected_value = 23.821458421977443
    result = rms_speed_of_molecule(273, 12)
    assert result == pytest.approx(expected_value)

def test_rms_speed_of_molecule_normal_case():
    """Test a standard, valid input case to ensure the main formula calculation is correct."""
    # FIX: This test ensures the core calculation works for inputs not explicitly in doctests.
    # Using inputs that result in a clean calculation if possible, or relying on the doc tests for ground truth.
    # Let's use inputs that are slightly different from the doctests.
    temp = 300.0
    mass = 1.6666666666666667  # Approx molar mass of Argon
    # Expected calculation: (3 * 8.3144598 * 300 / 1.6666666666666667) ** 0.5
    expected_value = (3 * UNIVERSAL_GAS_CONSTANT * temp / mass) ** 0.5
    result = rms_speed_of_molecule(temp, mass)
    assert result == pytest.approx(expected_value)

def test_rms_speed_of_molecule_edge_case_low_temperature():
    """Test the boundary condition for temperature: T approaches 0 (but remains positive)."""
    # FIX: Testing a very small positive temperature to check numerical stability near the lower bound.
    temp = 1e-9
    mass = 10.0
    expected_value = (3 * UNIVERSAL_GAS_CONSTANT * temp / mass) ** 0.5
    result = rms_speed_of_molecule(temp, mass)
    assert result == pytest.approx(expected_value)

def test_rms_speed_of_molecule_edge_case_zero_temperature_raises_exception():
    """Test the boundary condition where temperature is exactly 0 K, which should raise an Exception."""
    # FIX: Explicitly test the exception raised when temperature is 0, as the code checks for temperature < 0.
    with pytest.raises(Exception, match="Temperature cannot be less than 0 K"):
        rms_speed_of_molecule(0.0, 10.0)

def test_rms_speed_of_molecule_edge_case_zero_molar_mass_raises_exception():
    """Test the boundary condition where molar mass is exactly 0, which should raise an Exception."""
    # FIX: Explicitly test the exception raised when molar_mass is 0, as the code checks for molar_mass <= 0.
    with pytest.raises(Exception, match="Molar mass cannot be less than or equal to 0 kg/mol"):
        rms_speed_of_molecule(100.0, 0.0)

def test_rms_speed_of_molecule_edge_case_negative_molar_mass_raises_exception():
    """Test the boundary condition where molar mass is negative, which should raise an Exception."""
    # FIX: Explicitly test the exception raised when molar_mass is negative.
    with pytest.raises(Exception, match="Molar mass cannot be less than or equal to 0 kg/mol"):
        rms_speed_of_molecule(100.0, -1.0)