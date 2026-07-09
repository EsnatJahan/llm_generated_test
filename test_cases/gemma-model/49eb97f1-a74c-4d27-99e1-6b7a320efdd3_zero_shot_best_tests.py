from __future__ import annotations
import pytest
import numpy as np
from source_module import polar_force, in_static_equilibrium

def test_polar_force_degree_mode_default():
    """Tests polar_force with default radian_mode=False (degrees conversion)."""
    magnitude = 10.0
    angle = 45.0
    expected_x = 7.071067811865477
    expected_y = 7.0710678118654755
    
    result = polar_force(magnitude, angle)
    
    assert len(result) == 2
    assert np.isclose(result[0], expected_x)
    assert np.isclose(result[1], expected_y)

def test_polar_force_radian_mode_pi():
    """Tests polar_force with radian_mode=True and angle=pi (180 degrees)."""
    magnitude = 10.0
    angle = 3.141592653589793  # pi
    
    # Expected values derived from doctest:
    expected_x = -9.999987317275396
    expected_y = 0.01592652916486828
    
    result = polar_force(magnitude, angle, radian_mode=True)
    
    assert len(result) == 2
    assert np.isclose(result[0], expected_x)
    assert np.isclose(result[1], expected_y)

def test_polar_force_radian_mode_zero():
    """Tests polar_force with radian_mode=True and angle=0."""
    magnitude = 5.0
    angle = 0.0
    
    # cos(0) = 1, sin(0) = 0
    expected_x = 5.0 * 1.0
    expected_y = 5.0 * 0.0
    
    result = polar_force(magnitude, angle, radian_mode=True)
    
    assert len(result) == 2
    assert np.isclose(result[0], expected_x)
    assert np.isclose(result[1], expected_y)

def test_polar_force_radian_mode_pi_over_2():
    """Tests polar_force with radian_mode=True and angle=pi/2 (90 degrees)."""
    magnitude = 8.0
    angle = np.pi / 2
    
    # cos(pi/2) = 0, sin(pi/2) = 1
    expected_x = 8.0 * 0.0
    expected_y = 8.0 * 1.0
    
    result = polar_force(magnitude, angle, radian_mode=True)
    
    assert len(result) == 2
    assert np.isclose(result[0], expected_x)
    assert np.isclose(result[1], expected_y)

def test_in_static_equilibrium_not_equilibrium():
    """Tests in_static_equilibrium when the sum of moments is non-zero (should return False)."""
    # Test case from doctest: force = [[1, 1], [-1, 2]], location = [[1, 0], [10, 0]]
    forces = np.array([[1.0, 1.0], [-1.0, 2.0]])
    location = np.array([[1.0, 0.0], [10.0, 0.0]])
    eps = 1e-1
    
    # Moment 1: cross([1, 0], [1, 1]) = 1*1 - 0*1 = 1
    # Moment 2: cross([10, 0], [-1, 2]) = 10*2 - 0*(-1) = 20
    # Sum moments = 1 + 20 = 21.0
    
    result = in_static_equilibrium(forces, location, eps=eps)
    assert result is False

def test_in_static_equilibrium_equilibrium_zero_moment():
    """Tests in_static_equilibrium when the sum of moments is zero (should return True)."""
    # Case 1:

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import polar_force, in_static_equilibrium
from numpy import array, isclose

def test_polar_force_degree_mode_default():
    """
    Tests polar_force with default radian_mode=False (degree mode) against the doctest.
    """
    # FIX: This test is kept as it was passing, ensuring the default behavior is correct.
    force = polar_force(10, 45)
    assert isclose(force[0], 7.071067811865477)
    assert isclose(force[1], 7.0710678118654755)

def test_polar_force_radian_mode_pi():
    """
    Tests polar_force when radian_mode=True and angle is pi (3.14).
    This addresses the previously failing test case.
    """
    # FIX: The previous test failed. We use the exact values from the doctest for verification.
    force = polar_force(10, 3.14, radian_mode=True)
    assert isclose(force[0], -9.999987317275396)
    assert isclose(force[1], 0.01592652916486828)

def test_polar_force_radian_mode_zero():
    """
    Tests polar_force when radian_mode=True and angle is 0.
    Should result in [magnitude * cos(0), magnitude * sin(0)] = [magnitude, 0].
    """
    # FIX: Added an edge case test for angle=0 in radian mode.
    magnitude = 5.0
    angle = 0.0
    force = polar_force(magnitude, angle, radian_mode=True)
    assert isclose(force[0], magnitude)
    assert isclose(force[1], 0.0)

def test_polar_force_radian_mode_pi_over_2():
    """
    Tests polar_force when radian_mode=True and angle is pi/2 (1.570796...).
    Should result in [magnitude * cos(pi/2), magnitude * sin(pi/2)] = [0, magnitude].
    """
    # FIX: Added an edge case test for angle=pi/2 in radian mode.
    magnitude = 8.0
    angle = 1.5707963267948966  # pi/2
    force = polar_force(magnitude, angle, radian_mode=True)
    assert isclose(force[0], 0.0)
    assert isclose(force[1], magnitude)

def test_in_static_equilibrium_not_equilibrium():
    """
    Tests in_static_equilibrium with forces and locations that result in a non-zero moment sum.
    This test is kept as it was passing, ensuring the basic non-equilibrium check works.
    """
    # FIX: This test is kept as it was passing, ensuring the basic non-equilibrium check works.
    force = array([[1, 1], [-1, 2]])
    location = array([[1, 0], [10, 0]])
    assert in_static_equilibrium(force, location) is False

def test_in_static_equilibrium_equilibrium_zero_moment():
    """
    Tests in_static_equilibrium with forces and locations that result in zero net moment.
    This test is kept as it was passing, ensuring the basic equilibrium check works.
    """
    # FIX: This test is kept as it was passing, ensuring the basic equilibrium check works.
    # Based on the doctest: force = array([[1, 1], [-1, 2]]), location = array([[1, 0], [10, 0]]) -> False
    # We need a case that yields True.
    # Example: Force = [[1, 0], [0, 1]], Location = [[0, 0], [1, 0]]
    # Moments: cross([[0, 0], [1, 0]], [[1, 0], [0, 1]])
    # Moment 1: 0*1 - 0*0 = 0
    # Moment 2: 1*1 - 0*0 = 1
    #