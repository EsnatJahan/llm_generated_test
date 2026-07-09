import pytest
import numpy as np
from source_module import hypercube_points

def test_hypercube_points_basic_case():
    """Test generation of points with standard positive inputs."""
    num_points = 10
    hypercube_size = 2.0
    num_dimensions = 3
    
    points = hypercube_points(num_points, hypercube_size, num_dimensions)
    
    # Check the shape of the returned array
    assert points.shape == (num_points, num_dimensions)
    
    # Check that all generated values are within the expected range [0, hypercube_size)
    # Since rng.random() generates [0.0, 1.0), the result should be [0.0, hypercube_size)
    assert np.all(points >= 0.0)
    assert np.all(points < hypercube_size)

def test_hypercube_points_single_point():
    """Test case where only one point is requested."""
    num_points = 1
    hypercube_size = 5.0
    num_dimensions = 2
    
    points = hypercube_points(num_points, hypercube_size, num_dimensions)
    
    assert points.shape == (1, num_dimensions)
    assert isinstance(points, np.ndarray)
    
    # Check bounds for the single point
    assert points[0, 0] >= 0.0
    assert points[0, 0] < hypercube_size
    assert points[0, 1] >= 0.0
    assert points[0, 1] < hypercube_size

def test_hypercube_points_zero_points():
    """Test case where zero points are requested."""
    num_points = 0
    hypercube_size = 10.0
    num_dimensions = 4
    
    points = hypercube_points(num_points, hypercube_size, num_dimensions)
    
    # Expected shape should be (0, num_dimensions)
    assert points.shape == (0, num_dimensions)
    assert points.size == 0

def test_hypercube_points_zero_size():
    """Test case where the hypercube size is zero."""
    num_points = 5
    hypercube_size = 0.0
    num_dimensions = 3
    
    points = hypercube_points(num_points, hypercube_size, num_dimensions)
    
    # If size is 0, all points should be 0.0 * random_value = 0.0
    assert points.shape == (num_points, num_dimensions)
    assert np.all(points == 0.0)

def test_hypercube_points_one_dimension():
    """Test case for a 1-dimensional hypercube (a line segment)."""
    num_points = 5
    hypercube_size = 10.0
    num_dimensions = 1
    
    points = hypercube_points(num_points, hypercube_size, num_dimensions)
    
    assert points.shape == (num_points, num_dimensions)
    
    # Check bounds for 1D
    assert np.all(points >= 0.0)
    assert np.all(points < hypercube_size)

def test_hypercube_points_float_size():
    """Test case using a non-integer hypercube size."""
    num_points = 3
    hypercube_size = 1.5
    num_dimensions = 2
    
    points = hypercube_points(num_points, hypercube_size, num_dimensions)
    
    assert points.shape == (num_points, num_dimensions)
    
    # Check bounds
    assert np.all(points >= 0.0)
    assert np.all(points < hypercube_size)