import pytest
from source_module import avg_speed_of_molecule, mps_speed_of_molecule
from scipy.constants import R, pi

def test_avg_speed_of_molecule_normal_case():
    """Tests the average speed calculation with standard valid inputs."""
    # Known correct value: avg_speed_of_molecule(273, 0.028) == 454.3488755062257
    expected_value = 454.3488755062257
    result = avg_speed_of_molecule(273, 0.028)
    assert result == pytest.approx(expected_value)

def test_avg_speed_of_molecule_another_normal_case():
    """Tests the average speed calculation with another standard valid input."""
    # Known correct value: avg_speed_of_molecule(300, 0.032) == 445.5257273433045
    expected_value = 445.5257273433045
    result = avg_speed_of_molecule(300, 0.032)
    assert result == pytest.approx(expected_value)

def test_avg_speed_of_molecule_boundary_temperature_zero():
    """Tests the boundary condition where temperature is exactly 0 K (should pass)."""
    # If T=0, v_avg = sqrt(8RT/pi*M) = 0.
    result = avg_speed_of_molecule(0.0, 0.028)
    assert result == 0.0

def test_avg_speed_of_molecule_boundary_molar_mass_positive_small():
    """Tests the boundary condition with a very small positive molar mass."""
    # Test with a small positive molar mass
    temp = 300.0
    molar_mass = 1e-10  # Small positive value
    result = avg_speed_of_molecule(temp, molar_mass)
    assert result > 0.0

def test_avg_speed_of_molecule_invalid_negative_temperature():
    """Tests that an exception is raised for negative temperatures."""
    with pytest.raises(Exception, match="Absolute temperature cannot be less than 0 K"):
        avg_speed_of_molecule(-273, 0.028)

def test_avg_speed_of_molecule_invalid_zero_molar_mass():
    """Tests that an exception is raised for zero molar mass."""
    with pytest.raises(Exception, match="Molar mass should be greater than 0 kg/mol"):
        avg_speed_of_molecule(273, 0.0)

def test_avg_speed_of_molecule_invalid_negative_molar_mass():
    """Tests that an exception is raised for negative molar mass."""
    with pytest.raises(Exception, match="Molar mass should be greater than 0 kg/mol"):
        avg_speed_of_molecule(273, -0.028)

def test_mps_speed_of_molecule_normal_case():
    """Tests the most probable speed calculation with standard valid inputs."""
    # Known correct value: mps_speed_of_molecule(273, 0.028) == 402.65620702280023
    expected_value = 402.65620702280023
    result = mps_speed_of_molecule(273, 0.028)
    assert result == pytest.approx(expected_value)

def test_mps_speed_of_molecule_another_normal_case():
    """Tests the most probable speed calculation with another standard valid input."""
    # Known correct value: mps_speed_of_molecule(300, 0.032) == 394.8368955535605
    expected_value = 394.8368955535605
    result = mps_speed_of_molecule(300, 0.032)
    assert result == pytest.approx(expected_value)

# --- New tests from Iteration 2 ---
from scipy.constants import R, pi
import pytest
from unittest.mock import patch
from source_module import avg_speed_of_molecule, mps_speed_of_molecule

# FIX: Test the specific return value for avg_speed_of_molecule using the docstring example.
def test_avg_speed_of_molecule_docstring_case():
    """Tests avg_speed_of_molecule with the first example from the docstring."""
    expected_value = 454.3488755062257
    assert avg_speed_of_molecule(273, 0.028) == expected_value

# FIX: Test the specific return value for avg_speed_of_molecule using the second docstring example.
def test_avg_speed_of_molecule_second_docstring_case():
    """Tests avg_speed_of_molecule with the second example from the docstring."""
    expected_value = 445.5257273433045
    assert avg_speed_of_molecule(300, 0.032) == expected_value

# FIX: Test the specific return value for mps_speed_of_molecule using the first example from the docstring.
def test_mps_speed_of_molecule_docstring_case():
    """Tests mps_speed_of_molecule with the first example from the docstring."""
    expected_value = 402.65620702280023
    assert mps_speed_of_molecule(273, 0.028) == expected_value

# FIX: Test the specific return value for mps_speed_of_molecule using the second example from the docstring.
def test_mps_speed_of_molecule_second_docstring_case():
    """Tests mps_speed_of_molecule with the second example from the docstring."""
    expected_value = 394.8368955535605
    assert mps_speed_of_molecule(300, 0.032) == expected_value

# FIX: Test the branch where temperature < 0 is true for avg_speed_of_molecule (Line 95).
def test_avg_speed_of_molecule_negative_temperature_raises_exception():
    """Tests that avg_speed_of_molecule raises an Exception when temperature is negative."""
    with pytest.raises(Exception, match="Absolute temperature cannot be less than 0 K"):
        avg_speed_of_molecule(-273, 0.028)

# FIX: Test the branch where molar_mass <= 0 is true for avg_speed_of_molecule (Line 97).
def test_avg_speed_of_molecule_zero_molar_mass_raises_exception():
    """Tests that avg_speed_of_molecule raises an Exception when molar_mass is zero."""
    with pytest.raises(Exception, match="Molar mass should be greater than 0 kg/mol"):
        avg_speed_of_molecule(273, 0.0)

# FIX: Test the branch where molar_mass <= 0 is true for avg_speed_of_molecule (Line 97, negative case).
def test_avg_speed_of_molecule_negative_molar_mass_raises_exception():
    """Tests that avg_speed_of_molecule raises an Exception when molar_mass is negative."""
    with pytest.raises(Exception, match="Molar mass should be greater than 0 kg/mol"):
        avg_speed_of_molecule(273, -0.028)

# FIX: Test the branch where temperature < 0 is true for mps_speed_of_molecule (Line 105).
def test_mps_speed_of_molecule_negative_temperature_raises_exception():
    """Tests that mps_speed_of_molecule raises an Exception when temperature is negative."""
    with pytest.raises(Exception, match="Absolute temperature cannot be less than 0 K"):
        mps_speed_of_molecule(-273, 0.028)

# FIX: Test the branch where molar_mass <= 0 is true for mps_speed_of_molecule (Line 107).