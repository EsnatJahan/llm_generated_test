import pytest
import numpy as np
from source_module import hypercube_points

def test_hypercube_points_basic_case():
    """
    Tests the function with standard, positive integer inputs.
    Verifies the shape and scaling of the output array.
    """
    num_points = 10
    hypercube_size = 5.0
    num_dimensions = 3

    points = hypercube_points(num_points, hypercube_size, num_dimensions)

    # Check the shape of the returned array
    assert points.shape == (num_points, num_dimensions)

    # Check if all values are within the expected range [0, hypercube_size)
    # Since rng.random() generates [0.0, 1.0), the result should be [0.0, hypercube_size)
    assert np.all(points >= 0.0)
    assert np.all(points < hypercube_size)

def test_hypercube_points_single_point():
    """
    Tests the function when only one point is requested.
    """
    num_points = 1
    hypercube_size = 10.0
    num_dimensions = 2

    points = hypercube_points(num_points, hypercube_size, num_dimensions)

    # Check the shape
    assert points.shape == (1, num_dimensions)

    # Check the value range
    assert points[0, 0] >= 0.0
    assert points[0, 0] < hypercube_size
    assert points[0, 1] >= 0.0
    assert points[0, 1] < hypercube_size

def test_hypercube_points_zero_points():
    """
    Tests the edge case where num_points is zero.
    Should return an array with shape (0, num_dimensions).
    """
    num_points = 0
    hypercube_size = 5.0
    num_dimensions = 4

    points = hypercube_points(num_points, hypercube_size, num_dimensions)

    # Check the shape
    assert points.shape == (0, num_dimensions)
    # Check that the array is empty
    assert points.size == 0

def test_hypercube_points_zero_size():
    """
    Tests the edge case where hypercube_size is zero.
    All generated points should be 0.0.
    """
    num_points = 5
    hypercube_size = 0.0
    num_dimensions = 2

    points = hypercube_points(num_points, hypercube_size, num_dimensions)

    # Check the shape
    assert points.shape == (num_points, num_dimensions)

    # Check that all values are exactly 0.0
    assert np.all(points == 0.0)

def test_hypercube_points_one_dimension():
    """
    Tests the case where the hypercube is 1-dimensional (a line segment).
    """
    num_points = 5
    hypercube_size = 10.0
    num_dimensions = 1

    points = hypercube_points(num_points, hypercube_size, num_dimensions)

    # Check the shape
    assert points.shape == (num_points, num_dimensions)

    # Check the value range
    assert np.all(points >= 0.0)
    assert np.all(points < hypercube_size)

def test_hypercube_points_float_size():
    """
    Tests the function using floating-point values for hypercube_size.
    """
    num_points = 3
    hypercube_size = 1.2345
    num_dimensions = 2

    points = hypercube_points(num_points, hypercube_size, num_dimensions)

    # Check the shape
    assert points.shape == (num_points, num_dimensions)

    # Check the value range
    assert np.all(points >= 0.0)
    assert np.all(points < hypercube_size)