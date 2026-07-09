from __future__ import annotations
import pytest
import numpy as np
from source_module import polar_force, in_static_equilibrium

def test_polar_force_degree_mode_45_degrees():
    """Tests polar_force with angle 45 degrees in default (degree) mode."""
    magnitude = 10.0
    angle = 45.0
    expected_x = 7.071067811865477
    expected_y = 7.0710678118654755
    result = polar_force(magnitude, angle)
    
    assert isinstance(result, list)
    assert len(result) == 2
    assert np.isclose(result[0], expected_x)
    assert np.isclose(result[1], expected_y)

def test_polar_force_radian_mode_pi():
    """Tests polar_force with angle pi radians in radian_mode=True."""
    magnitude = 10.0
    angle = 3.14
    result = polar_force(magnitude, angle, radian_mode=True)
    
    # Expected values derived from doctest:
    expected_x = -9.999987317275396
    expected_y = 0.01592652916486828
    
    assert isinstance(result, list)
    assert np.isclose(result[0], expected_x)
    assert np.isclose(result[1], expected_y)

def test_polar_force_radian_mode_zero():
    """Tests polar_force with angle 0 radians in radian_mode=True."""
    magnitude = 5.0
    angle = 0.0
    result = polar_force(magnitude, angle, radian_mode=True)
    
    # cos(0) = 1, sin(0) = 0
    expected_x = 5.0 * 1.0
    expected_y = 5.0 * 0.0
    
    assert isinstance(result, list)
    assert np.isclose(result[0], expected_x)
    assert np.isclose(result[1], expected_y)

def test_polar_force_radian_mode_pi_half():
    """Tests polar_force with angle pi/2 radians in radian_mode=True."""
    magnitude = 8.0
    angle = np.pi / 2
    result = polar_force(magnitude, angle, radian_mode=True)
    
    # cos(pi/2) = 0, sin(pi/2) = 1
    expected_x = 8.0 * 0.0
    expected_y = 8.0 * 1.0
    
    assert isinstance(result, list)
    assert np.isclose(result[0], expected_x)
    assert np.isclose(result[1], expected_y)

def test_in_static_equilibrium_not_equilibrium():
    """Tests in_static_equilibrium where the sum of moments is non-zero (should return False)."""
    # Test case from doctest: force = [[1, 1], [-1, 2]], location = [[1, 0], [10, 0]]
    forces = np.array([[1.0, 1.0], [-1.0, 2.0]])
    location = np.array([[1.0, 0.0], [10.0, 0.0]])
    eps = 1e-1
    
    result = in_static_equilibrium(forces, location, eps=eps)
    assert result is False

def test_in_static_equilibrium_equilibrium_zero_moment():
    """Tests in_static_equilibrium where the sum of moments is exactly zero (should return True)."""
    # Case 1: Zero force
    forces_zero = np.array([[0.0, 0.0], [0.0, 0.0]])
    location_any = np.array([[1.0, 1.0], [10.0, 0.0]])
    result_zero_force = in_static_equilibrium(forces_zero, location_any, eps=1e-1)
    assert result_zero_force is True

    # Case 2: Balanced moments (e.g., two equal