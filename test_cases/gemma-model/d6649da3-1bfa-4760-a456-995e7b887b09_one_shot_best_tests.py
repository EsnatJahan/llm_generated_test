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
    p = Point(10, 20, 30)
    expected_repr = "Point(10, 20, 30)"
    assert repr(p) == expected_repr

def test_distance_from_doctest_example():
    """Test the distance calculation using the values provided in the doctest."""
    point1 = Point(2, -1, 7)
    point2 = Point(1, -3, 5)
    # Expected result is 3.0 based on the doctest
    expected_distance = 3.0
    result = distance(point1, point2)
    assert result == expected_distance

def test_distance_zero_distance():
    """Test distance calculation when points are identical (distance should be 0)."""
    point = Point(5, 5, 5)
    result = distance(point, point)
    assert result == 0.0

def test_distance_along_axis():
    """Test distance calculation along a single axis (e.g., x-axis)."""
    point1 = Point(0, 0, 0)
    point2 = Point(5, 0, 0)
    expected_distance = 5.0
    result = distance(point1, point2)
    assert result == expected_distance

def test_distance_3d_case():
    """Test distance calculation for a general 3D case."""
    point1 = Point(1, 1, 1)
    point2 = Point(4, 5, 1)
    # Calculation: sqrt((4-1)^2 + (5-1)^2 + (1-1)^2) = sqrt(3^2 + 4^2 + 0^2) = sqrt(9 + 16) = sqrt(25) = 5.0
    expected_distance = 5.0
    result = distance(point1, point2)
    assert result == expected_distance

def test_distance_negative_coordinates():
    """Test distance calculation involving negative coordinates."""
    point1 = Point(-1, -1, -1)
    point2 = Point(2, -1, 1)
    # Calculation: sqrt((2 - (-1))^2 + (-1 - (-1))^2 + (1 - (-1))^2) = sqrt(3^2 + 0^2 + 2^2) = sqrt(9 + 4) = sqrt(13)
    expected_distance = math.sqrt(13)
    result = distance(point1, point2)
    assert result == expected_distance