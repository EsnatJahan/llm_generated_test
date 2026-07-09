from collections import namedtuple
import pytest
from source_module import *

def test_center_of_mass_example_one():
    """Tests the center of mass calculation based on the first doctest example."""
    particles = [
        Particle(1.5, 4, 3.4, 4),
        Particle(5, 6.8, 7, 8.1),
        Particle(9.4, 10.1, 11.6, 12)
    ]
    expected = Coord3D(x=6.61, y=7.98, z=8.69)
    result = center_of_mass(particles)
    assert result == expected

def test_center_of_mass_example_two():
    """Tests the center of mass calculation based on the second doctest example."""
    particles = [
        Particle(1, 2, 3, 4),
        Particle(5, 6, 7, 8),
        Particle(9, 10, 11, 12)
    ]
    expected = Coord3D(x=6.33, y=7.33, z=8.33)
    result = center_of_mass(particles)
    assert result == expected

def test_center_of_mass_with_negative_mass():
    """Tests that a ValueError is raised if any particle has a non-positive mass."""
    particles = [
        Particle(1, 2, 3, -4),
        Particle(5, 6, 7, 8),
        Particle(9, 10, 11, 12)
    ]
    with pytest.raises(ValueError, match="Mass of all particles must be greater than 0"):
        center_of_mass(particles)

def test_center_of_mass_with_zero_mass():
    """Tests that a ValueError is raised if any particle has zero mass."""
    particles = [
        Particle(1, 2, 3, 0),
        Particle(5, 6, 7, 8),
        Particle(9, 10, 11, 12)
    ]
    with pytest.raises(ValueError, match="Mass of all particles must be greater than 0"):
        center_of_mass(particles)

def test_center_of_mass_empty_list():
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
        Particle(1, 1, 1, 1),
        Particle(3, 3, 3, 1)
    ]
    # Expected Xcm = (1*1 + 3*1) / (1 + 1) = 4 / 2 = 2.0
    # Expected Ycm = (1*1 + 3*1) / (1 + 1) = 4 / 2 = 2.0
    # Expected Zcm = (1*1 + 3*1) / (1 + 1) = 4 / 2 = 2.0
    expected = Coord3D(x=2.0, y=2.0, z=2.0)
    result = center_of_mass(particles)
    assert result == expected

def test_center_of_mass_floating_point_result():
    """Tests a case where the result requires rounding to two decimal places."""
    particles = [
        Particle(1.0, 1.0, 1.0, 3),
        Particle(10.0, 10.0, 10.0, 1)
    ]
    # Expected Xcm = (1*3 + 1