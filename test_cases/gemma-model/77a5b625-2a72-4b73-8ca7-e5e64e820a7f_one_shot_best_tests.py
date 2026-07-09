import pytest
from source_module import kinetic_energy

def test_kinetic_energy_positive_mass_positive_velocity():
    """Test kinetic energy calculation with positive mass and positive velocity."""
    # kinetic_energy(10,10) -> 0.5 * 10 * |10| * |10| = 500.0
    assert kinetic_energy(10.0, 10.0) == 500.0

def test_kinetic_energy_zero_mass():
    """Test kinetic energy calculation when mass is zero."""
    # kinetic_energy(0, 10) -> 0.5 * 0 * 10 * 10 = 0.0
    assert kinetic_energy(0.0, 10.0) == 0.0

def test_kinetic_energy_zero_velocity():
    """Test kinetic energy calculation when velocity is zero."""
    # kinetic_energy(10, 0) -> 0.5 * 10 * 0 * 0 = 0.0
    assert kinetic_energy(10.0, 0.0) == 0.0

def test_kinetic_energy_negative_velocity():
    """Test kinetic energy calculation with negative velocity (should use absolute value)."""
    # kinetic_energy(20, -20) -> 0.5 * 20 * |-20| * |-20| = 0.5 * 20 * 400 = 4000.0
    assert kinetic_energy(20.0, -20.0) == 4000.0

def test_kinetic_energy_zero_mass_zero_velocity():
    """Test kinetic energy calculation when both mass and velocity are zero."""
    # kinetic_energy(0, 0) -> 0.0
    assert kinetic_energy(0.0, 0.0) == 0.0

def test_kinetic_energy_small_values():
    """Test kinetic energy calculation with small positive values."""
    # kinetic_energy(2, 2) -> 0.5 * 2 * 2 * 2 = 4.0
    assert kinetic_energy(2.0, 2.0) == 4.0

def test_kinetic_energy_large_values():
    """Test kinetic energy calculation with larger values."""
    # kinetic_energy(100, 100) -> 0.5 * 100 * 100 * 100 = 500000.0
    assert kinetic_energy(100.0, 100.0) == 500000.0

def test_kinetic_energy_float_inputs():
    """Test kinetic energy calculation with float inputs."""
    # Test case: mass=1.5, velocity=3.0
    # Expected: 0.5 * 1.5 * 3.0 * 3.0 = 0.5 * 1.5 * 9.0 = 6.75
    assert kinetic_energy(1.5, 3.0) == 6.75

def test_kinetic_energy_negative_mass_raises_value_error():
    """Test that a ValueError is raised when mass is negative."""
    with pytest.raises(ValueError) as excinfo:
        kinetic_energy(-1.0, 10.0)
    assert "The mass of a body cannot be negative" in str(excinfo.value)