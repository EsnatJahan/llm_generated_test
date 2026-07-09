import pytest
import math
from source_module import escape_velocity

def test_escape_velocity_earth():
    """Tests the escape velocity calculation for Earth using known values."""
    expected_velocity = 11185.978
    result = escape_velocity(mass=5.972e24, radius=6.371e6)
    assert result == expected_velocity

def test_escape_velocity_moon():
    """Tests the escape velocity calculation for the Moon using known values."""
    expected_velocity = 2376.307
    result = escape_velocity(mass=7.348e22, radius=1.737e6)
    assert result == expected_velocity

def test_escape_velocity_jupiter():
    """Tests the escape velocity calculation for Jupiter using known values."""
    expected_velocity = 60199.545
    result = escape_velocity(mass=1.898e27, radius=6.9911e7)
    assert result == expected_velocity

def test_escape_velocity_zero_mass():
    """Tests the escape velocity when mass is zero, expecting 0.0."""
    expected_velocity = 0.0
    result = escape_velocity(mass=0, radius=1.0)
    assert result == expected_velocity

def test_escape_velocity_zero_radius_raises_error():
    """Tests that a ZeroDivisionError is raised when radius is zero."""
    with pytest.raises(ZeroDivisionError) as excinfo:
        escape_velocity(mass=1.0, radius=0)
    assert "Radius cannot be zero." in str(excinfo.value)

def test_escape_velocity_small_values():
    """Tests escape velocity with small, non-standard inputs."""
    # Test case derived from formula: v = sqrt(2 * G * M / R)
    # G = 6.67430e-11
    mass = 1.0  # kg
    radius = 1.0  # m
    # Expected raw calculation: sqrt(2 * 6.67430e-11 * 1.0 / 1.0) = sqrt(1.33486e-10) approx 1.155336e-5
    expected_velocity = round(math.sqrt(2 * 6.67430e-11 * mass / radius), 3)
    result = escape_velocity(mass=mass, radius=radius)
    assert result == expected_velocity

def test_escape_velocity_large_values():
    """Tests escape velocity with very large inputs."""
    mass = 1e30  # kg
    radius = 1e10  # m
    expected_velocity = round(math.sqrt(2 * 6.67430e-11 * mass / radius), 3)
    result = escape_velocity(mass=mass, radius=radius)
    assert result == expected_velocity