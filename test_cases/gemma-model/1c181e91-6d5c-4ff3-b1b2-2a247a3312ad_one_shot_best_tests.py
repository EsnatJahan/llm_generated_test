import pytest
from source_module import avg_speed_of_molecule, mps_speed_of_molecule
from scipy.constants import R, pi

def test_avg_speed_of_molecule_normal_case_nitrogen():
    """Tests avg_speed_of_molecule with standard values for Nitrogen at 273 K."""
    expected_value = 454.3488755062257
    result = avg_speed_of_molecule(273, 0.028)
    assert result == pytest.approx(expected_value)

def test_avg_speed_of_molecule_normal_case_oxygen():
    """Tests avg_speed_of_molecule with standard values for Oxygen at 300 K."""
    expected_value = 445.5257273433045
    result = avg_speed_of_molecule(300, 0.032)
    assert result == pytest.approx(expected_value)

def test_avg_speed_of_molecule_boundary_case_zero_temperature():
    """Tests that avg_speed_of_molecule raises an exception for negative temperature."""
    with pytest.raises(Exception, match="Absolute temperature cannot be less than 0 K"):
        avg_speed_of_molecule(-273, 0.028)

def test_avg_speed_of_molecule_boundary_case_zero_molar_mass():
    """Tests that avg_speed_of_molecule raises an exception for zero molar mass."""
    with pytest.raises(Exception, match="Molar mass should be greater than 0 kg/mol"):
        avg_speed_of_molecule(273, 0)

def test_avg_speed_of_molecule_positive_inputs():
    """Tests avg_speed_of_molecule with positive, non-standard inputs."""
    # Test with a different temperature and molar mass
    temp = 500.0
    mass = 0.04
    result = avg_speed_of_molecule(temp, mass)
    assert isinstance(result, float)
    assert result > 0

def test_mps_speed_of_molecule_normal_case_nitrogen():
    """Tests mps_speed_of_molecule with standard values for Nitrogen at 273 K."""
    expected_value = 402.65620702280023
    result = mps_speed_of_molecule(273, 0.028)
    assert result == pytest.approx(expected_value)

def test_mps_speed_of_molecule_normal_case_oxygen():
    """Tests mps_speed_of_molecule with standard values for Oxygen at 300 K."""
    expected_value = 394.8368955535605
    result = mps_speed_of_molecule(300, 0.032)
    assert result == pytest.approx(expected_value)

def test_mps_speed_of_molecule_boundary_case_zero_temperature():
    """Tests that mps_speed_of_molecule raises an exception for negative temperature."""
    with pytest.raises(Exception, match="Absolute temperature cannot be less than 0 K"):
        mps_speed_of_molecule(-273, 0.028)

def test_mps_speed_of_molecule_boundary_case_zero_molar_mass():
    """Tests that mps_speed_of_molecule raises an exception for zero molar mass."""
    with pytest.raises(Exception, match="Molar mass should be greater than 0 kg/mol"):
        mps_speed_of_molecule(273, 0)

def test_mps_speed_of_molecule_positive_inputs():
    """Tests mps_speed_of_molecule with positive, non-standard inputs."""
    # Test with a different temperature and molar mass
    temp = 400.0
    mass = 0.03
    result = mps_speed_of_molecule(temp, mass)
    assert isinstance(result, float)
    assert result > 0