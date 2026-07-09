from collections import namedtuple
import pytest
from source_module import *

def test_center_of_mass_example_one():
    """Tests the center of mass calculation for the first example provided in the docstring."""
    particles = [
        Particle(1.5, 4, 3.4, 4),
        Particle(5, 6.8, 7, 8.1),
        Particle(9.4, 10.1, 11.6, 12)
    ]
    expected = Coord3D(x=6.61, y=7.98, z=8.69)
    result = center_of_mass(particles)
    assert result == expected

def test_center_of_mass_example_two():
    """Tests the center of mass calculation for the second example provided in the docstring."""
    particles = [
        Particle(1, 2, 3, 4),
        Particle(5, 6, 7, 8),
        Particle(9, 10, 11, 12)
    ]
    expected = Coord3D(x=6.33, y=7.33, z=8.33)
    result = center_of_mass(particles)
    assert result == expected

def test_center_of_mass_negative_mass_raises_value_error():
    """Tests that a ValueError is raised if any particle has a non-positive mass (negative or zero)."""
    particles_with_zero_mass = [
        Particle(1, 2, 3, 0),
        Particle(5, 6, 7, 8),
        Particle(9, 10, 11, 12)
    ]
    with pytest.raises(ValueError, match="Mass of all particles must be greater than 0"):
        center_of_mass(particles_with_zero_mass)

    particles_with_negative_mass = [
        Particle(1, 2, 3, -4),
        Particle(5, 6, 7, 8),
        Particle(9, 10, 11, 12)
    ]
    with pytest.raises(ValueError, match="Mass of all particles must be greater than 0"):
        center_of_mass(particles_with_negative_mass)

def test_center_of_mass_empty_list_raises_value_error():
    """Tests that a ValueError is raised when an empty list of particles is provided."""
    particles = []
    with pytest.raises(ValueError, match="No particles provided"):
        center_of_mass(particles)

def test_center_of_mass_single_particle():
    """Tests the center of mass calculation for a single particle (should return the particle's coordinates)."""
    particles = [Particle(10, -5, 0, 5)]
    expected = Coord3D(x=10.0, y=-5.0, z=0.0)
    result = center_of_mass(particles)
    assert result == expected

def test_center_of_mass_simple_integers():
    """Tests a simple case with integer coordinates and masses."""
    particles = [
        Particle(0, 0, 0, 1),
        Particle(10, 0, 0, 1)
    ]
    # Expected Xcm = (0*1 + 10*1) / (1 + 1) = 10 / 2 = 5.0
    expected = Coord3D(x=5.0, y=0.0, z=0.0)
    result = center_of_mass(particles)
    assert result == expected

def test_center_of_mass_with_floating_point_results():
    """Tests a case where the calculation results in non-terminating decimals, checking rounding to two places."""
    particles = [
        Particle(1, 1, 1, 3),
        Particle(2, 2, 2, 3)
    ]
    # Expected Xcm = (1*3 + 2*3) / (3 + 3) = (3 + 6) / 6 = 9 / 6 = 1.5
    expected = Coord3D(x=1.5, y=1.5, z=1.5)
    result = center

# --- New tests from Iteration 2 ---
from collections import namedtuple
import pytest
from unittest.mock import patch
from source_module import *

def test_center_of_mass_example_one_from_docs():
    """
    Test case derived directly from the first doctest example in the source code.
    Verifies calculation with floating-point inputs and rounding to two decimal places.
    """
    # FIX: This test case is derived from the doctest example provided in the source code.
    particles = [
        Particle(1.5, 4, 3.4, 4),
        Particle(5, 6.8, 7, 8.1),
        Particle(9.4, 10.1, 11.6, 12)
    ]
    # Expected calculation check:
    # Total Mass = 4 + 8.1 + 12 = 24.1
    # Xcm numerator = (1.5*4) + (5*8.1) + (9.4*12) = 6.0 + 40.5 + 112.8 = 159.3
    # Xcm = 159.3 / 24.1 = 6.6126... -> round(6.6126..., 2) = 6.61
    # Ycm numerator = (4*4) + (6.8*8.1) + (10.1*12) = 16.0 + 55.08 + 121.2 = 192.28
    # Ycm = 192.28 / 24.1 = 7.9834... -> round(7.9834..., 2) = 7.98
    # Zcm numerator = (3.4*4) + (7*8.1) + (11.6*12) = 13.6 + 56.7 + 139.2 = 209.5
    # Zcm = 209.5 / 24.1 = 8.6912... -> round(8.6912..., 2) = 8.69
    expected = Coord3D(x=6.61, y=7.98, z=8.69)
    assert center_of_mass(particles) == expected

def test_center_of_mass_example_two_from_docs():
    """
    Test case derived directly from the second doctest example in the source code.
    Verifies calculation with integer inputs and rounding.
    """
    # FIX: This test case is derived from the second doctest example provided in the source code.
    particles = [
        Particle(1, 2, 3, 4),
        Particle(5, 6, 7, 8),
        Particle(9, 10, 11, 12)
    ]
    # Expected calculation check:
    # Total Mass = 4 + 8 + 12 = 24
    # Xcm numerator = (1*4) + (5*8) + (9*12) = 4 + 40 + 108 = 152
    # Xcm = 152 / 24 = 6.3333... -> round(6.3333..., 2) = 6.33
    # Ycm numerator = (2*4) + (6*8) + (10*12) = 8 + 48 + 120 = 176
    # Ycm = 176 / 24 = 7.3333... -> round(7.3333..., 2) = 7.33
    # Zcm numerator = (3*4) + (7*8) + (11*12) = 12 + 56 + 132 = 200
    # Zcm = 200 / 24 = 8.3333... -> round(8.3333..., 2) = 8.33
    expected = Coord3D(x=6.33, y=7.33, z=8.33)
    assert center_of_mass(particles) == expected