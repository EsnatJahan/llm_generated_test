import pytest
import math
from source_module import escape_velocity

def test_escape_velocity_earth():
    """Tests the escape velocity calculation for Earth based on provided example."""
    expected_velocity = 11185.978
    mass = 5.972e24
    radius = 6.371e6
    assert escape_velocity(mass=mass, radius=radius) == expected_velocity

def test_escape_velocity_moon():
    """Tests the escape velocity calculation for the Moon based on provided example."""
    expected_velocity = 2376.307
    mass = 7.348e22
    radius = 1.737e6
    assert escape_velocity(mass=mass, radius=radius) == expected_velocity

def test_escape_velocity_jupiter():
    """Tests the escape velocity calculation for Jupiter based on provided example."""
    expected_velocity = 60199.545
    mass = 1.898e27
    radius = 6.9911e7
    assert escape_velocity(mass=mass, radius=radius) == expected_velocity

def test_escape_velocity_zero_mass():
    """Tests the edge case where mass is zero, expecting zero velocity."""
    expected_velocity = 0.0
    mass = 0.0
    radius = 1.0
    assert escape_velocity(mass=mass, radius=radius) == expected_velocity

def test_escape_velocity_zero_radius_raises_error():
    """Tests that a ZeroDivisionError is raised when radius is zero."""
    mass = 1.0
    radius = 0.0
    with pytest.raises(ZeroDivisionError, match="Radius cannot be zero."):
        escape_velocity(mass=mass, radius=radius)

def test_escape_velocity_small_values():
    """Tests the calculation with small, non-standard values."""
    # Test case derived from formula: v = sqrt(2 * G * M / R)
    # G = 6.67430e-11
    mass = 1.0e20  # 10^20 kg
    radius = 1.0e5 # 10^5 m
    
    # Expected calculation: sqrt(2 * 6.67430e-11 * 1.0e20 / 1.0e5)
    # = sqrt(13.3486e4) = sqrt(133486) approx 365.35
    expected_velocity = round(math.sqrt(2 * 6.67430e-11 * 1.0e20 / 1.0e5), 3)
    
    assert escape_velocity(mass=mass, radius=radius) == expected_velocity

def test_escape_velocity_rounding():
    """Tests if the result is correctly rounded to 3 decimal places."""
    # Use inputs that might result in a non-terminating decimal
    mass = 1.0
    radius = 1.0
    
    # Calculate the raw value: sqrt(2 * 6.67430e-11 * 1.0 / 1.0) = sqrt(1.33486e-10) approx 1.155336
    # Rounded to 3 places should be 1.155
    expected_velocity = 1.155
    
    assert escape_velocity(mass=mass, radius=radius) == expected_velocity

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import escape_velocity
import math

def test_escape_velocity_rounding_correctness():
    """
    FIX: The previous test failed due to rounding issues. This test verifies the
    exact rounding behavior specified in the docstring examples, especially for
    values that might result in more than 3 decimal places before rounding.
    """
    # Test case derived from doctest: Earth
    mass_earth = 5.972e24
    radius_earth = 6.371e6
    expected_earth = 11185.978
    assert escape_velocity(mass=mass_earth, radius=radius_earth) == expected_earth

    # Test case derived from doctest: Moon
    mass_moon = 7.348e22
    radius_moon = 1.737e6
    expected_moon = 2376.307
    assert escape_velocity(mass=mass_moon, radius=radius_moon) == expected_moon

    # Test case derived from doctest: Jupiter
    mass_jupiter = 1.898e27
    radius_jupiter = 6.9911e7
    expected_jupiter = 60199.545
    assert escape_velocity(mass=mass_jupiter, radius=radius_jupiter) == expected_jupiter

def test_escape_velocity_zero_mass():
    """
    This test verifies the documented behavior for zero mass, which should result in 0.0.
    """
    # FIX: Ensure the zero mass case returns exactly 0.0 as per the doctest.
    assert escape_velocity(mass=0.0, radius=1.0) == 0.0

def test_escape_velocity_boundary_case_small_mass():
    """
    This test checks a small, non-zero mass and a standard radius to ensure
    the calculation is numerically stable and correctly rounded.
    """
    # FIX: Added a new test case to cover small, non-trivial inputs not covered by the main examples.
    mass = 1.0e20  # 10^20 kg
    radius = 1.0e5 # 10^5 m
    # Calculation: sqrt(2 * 6.67430e-11 * 1e20 / 1e5) = sqrt(13.3486e4) approx 365.35
    expected = round(math.sqrt(2 * 6.67430e-11 * 1.0e20 / 1.0e5), 3)
    assert escape_velocity(mass=mass, radius=radius) == expected

def test_escape_velocity_large_values():
    """
    This test checks behavior with very large inputs (e.g., very large mass and radius)
    to ensure floating-point arithmetic handles magnitudes correctly.
    """
    # FIX: Test with very large mass and radius to test numerical stability under extreme conditions.
    mass = 1e30  # Very large mass
    radius = 1e10 # Very large radius
    # Calculation: sqrt(2 * G * M / R) = sqrt(2 * 6.67430e-11 * 1e30 / 1e10) = sqrt(13348.6) approx 115.53
    expected = round(math.sqrt(2 * 6.67430e-11 * mass / radius), 3)
    assert escape_velocity(mass=mass, radius=radius) == expected

def test_escape_velocity_zero_radius_raises_error():
    """
    This test verifies that passing a radius of zero correctly raises a ZeroDivisionError,
    as documented in the docstring.
    """
    # FIX: This test verifies the exception handling path. We use pytest.raises to assert the error.
    with pytest.raises(ZeroDivisionError, match="Radius cannot be zero."):
        escape_velocity(mass=1.0, radius=0.0)