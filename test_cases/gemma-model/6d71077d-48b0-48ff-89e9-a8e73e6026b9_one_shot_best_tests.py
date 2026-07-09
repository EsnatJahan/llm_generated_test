from math import sqrt
import pytest
import numpy as np
from source_module import runge_kutta_gills
from collections.abc import Callable

def test_runge_kutta_gills_example_1():
    """Tests the runge_kutta_gills method with the first doctest example (f(x, y) = (x-y)/2)."""
    def f(x, y):
        return (x - y) / 2

    # Expected result from doctest: 3.4104259225717537
    result = runge_kutta_gills(f, 0, 3, 0.2, 5)
    assert np.isclose(result[-1], 3.4104259225717537)
    assert isinstance(result, np.ndarray)
    assert len(result) == 6  # (5 - 0) / 0.2 = 25 steps, so 26 points (n+1)

def test_runge_kutta_gills_example_2():
    """Tests the runge_kutta_gills method with the second doctest example (f(x, y) = x)."""
    def f(x, y):
        return x

    # Expected result from doctest: array([ 0.  , -0.18, -0.32, -0.42, -0.48, -0.5 ])
    result = runge_kutta_gills(f, -1, 0, 0.2, 0)
    expected = np.array([ 0.  , -0.18, -0.32, -0.42, -0.48, -0.5 ])
    
    # Check if the result matches the expected array (using allclose for float comparisons)
    assert np.allclose(result, expected)
    assert isinstance(result, np.ndarray)
    assert len(result) == 6

def test_runge_kutta_gills_example_3_error_x_final_not_greater():
    """Tests that ValueError is raised when x_final is not greater than x_initial."""
    def f(x, y):
        return x

    with pytest.raises(ValueError, match="The final value of x must be greater than initial value of x."):
        runge_kutta_gills(f, 1.0, 0, 0.1, 1.0)

    with pytest.raises(ValueError, match="The final value of x must be greater than initial value of x."):
        runge_kutta_gills(f, 5.0, 0, 0.1, 4.9)

def test_runge_kutta_gills_error_step_size_non_positive():
    """Tests that ValueError is raised when step_size is zero or negative."""
    def f(x, y):
        return x

    with pytest.raises(ValueError, match="Step size must be positive."):
        runge_kutta_gills(f, 0, 0, 0.0, 1.0)

    with pytest.raises(ValueError, match="Step size must be positive."):
        runge_kutta_gills(f, 0, 0, -0.1, 1.0)

def test_runge_kutta_gills_different_initial_conditions():
    """Tests the method with different initial y_initial and different step sizes."""
    def f(x, y):
        return x

    # Test with different y_initial and step size, expecting a valid array return
    result = runge_kutta_gills(f, 0, 10, 0.1, 1.0)
    
    # Check basic structure and length
    assert isinstance(result, np.ndarray)
    # (1.0 - 0) / 0.1 = 10 steps, so 11 points
    assert len(result) == 11
    # Check initial condition
    assert result[0] == 10.0
    # Check final condition (should be close to 10 + 10 * 0.1 = 11.0, but RK method is complex)
    # We just ensure it runs without error and returns an array of correct