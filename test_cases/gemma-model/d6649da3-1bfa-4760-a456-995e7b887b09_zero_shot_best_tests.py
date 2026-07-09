import pytest
import math
from source_module import Point, distance

def test_point_initialization():
    """Test the __init__ method of the Point class."""
    p = Point(1, 2, 3)
    assert p.x == 1
    assert p.y == 2
    assert p.z == 3

def test_point_repr():
    """Test the __repr__ method of the Point class."""
    p = Point(10, -5, 0)
    expected_repr = "Point(10, -5, 0)"
    assert repr(p) == expected_repr

def test_distance_from_doctest_example():
    """Test the distance calculation based on the provided doctest example."""
    point1 = Point(2, -1, 7)
    point2 = Point(1, -3, 5)
    # Expected distance is 3.0 as per the doctest
    expected_distance = 3.0
    actual_distance = distance(point1, point2)
    assert actual_distance == expected_distance

def test_distance_zero_distance():
    """Test distance calculation when points are identical (distance should be 0)."""
    point1 = Point(5, 5, 5)
    point2 = Point(5, 5, 5)
    expected_distance = 0.0
    actual_distance = distance(point1, point2)
    assert actual_distance == expected_distance

def test_distance_along_axis():
    """Test distance calculation for points differing only in one dimension (3D Pythagorean theorem check)."""
    # Distance between (0,0,0) and (3,0,0) should be 3.0
    point1 = Point(0, 0, 0)
    point2 = Point(3, 0, 0)
    expected_distance = 3.0
    actual_distance = distance(point1, point2)
    assert actual_distance == expected_distance

def test_distance_negative_coordinates():
    """Test distance calculation involving negative coordinates."""
    # Distance between (-1, -1, -1) and (2, 1, 1)
    # dx = 2 - (-1) = 3
    # dy = 1 - (-1) = 2
    # dz = 1 - (-1) = 2
    # Distance = sqrt(3^2 + 2^2 + 2^2) = sqrt(9 + 4 + 4) = sqrt(17)
    point1 = Point(-1, -1, -1)
    point2 = Point(2, 1, 1)
    expected_distance = math.sqrt(17)
    actual_distance = distance(point1, point2)
    assert actual_distance == pytest.approx(expected_distance)

def test_distance_large_coordinates():
    """Test distance calculation with large coordinates."""
    point1 = Point(1000, 0, 0)
    point2 = Point(1003, 0, 0)
    expected_distance = 3.0
    actual_distance = distance(point1, point2)
    assert actual_distance == expected_distance

def test_distance_complex_case():
    """Test a more complex distance calculation."""
    # point1 = (1, 1, 1)
    # point2 = (4, 5, 1)
    # dx = 3, dy = 4, dz = 0
    # Distance = sqrt(3^2 + 4^2 + 0^2) = sqrt(9 + 16) = sqrt(25) = 5.0
    point1 = Point(1, 1, 1)
    point2 = Point(4, 5, 1)
    expected_distance = 5.0
    actual_distance = distance(point1, point2)
    assert actual_distance == expected_distance