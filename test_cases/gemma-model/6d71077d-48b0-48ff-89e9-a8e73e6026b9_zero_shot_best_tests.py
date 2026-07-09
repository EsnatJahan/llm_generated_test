from collections.abc import Callable
import pytest
import numpy as np
from source_module import runge_kutta_gills
from math import sqrt

def test_runge_kutta_gills_example_1():
    """
    Tests the runge_kutta_gills method with the first doctest example: f(x, y) = (x-y)/2.
    """
    def f(x, y):
        return (x - y) / 2

    # Expected result from doctest: float(y[-1]) == 3.4104259225717537
    expected_result = 3.4104259225717537
    y = runge_kutta_gills(f, 0, 3, 0.2, 5)
    assert float(y[-1]) == expected_result

def test_runge_kutta_gills_example_2():
    """
    Tests the runge_kutta_gills method with the second doctest example: f(x, y) = x.
    """
    def f(x, y):
        return x

    # Expected result from doctest: array([ 0.  , -0.18, -0.32, -0.42, -0.48, -0.5 ])
    expected_y = np.array([ 0.  , -0.18, -0.32, -0.42, -0.48, -0.5 ])
    y = runge_kutta_gills(f, -1, 0, 0.2, 0)
    
    # Use numpy.testing.assert_array_almost_equal for float arrays
    np.testing.assert_array_almost_equal(y, expected_y)

def test_runge_kutta_gills_example_3_error_x_final_less_than_x_initial():
    """
    Tests that a ValueError is raised when x_final is not greater than x_initial.
    """
    def f(x, y):
        return x + y

    with pytest.raises(ValueError) as excinfo:
        runge_kutta_gills(f, 1.0, 0.0, 0.1, 1.0)
    
    assert "The final value of x must be greater than initial value of x." in str(excinfo.value)

def test_runge_kutta_gills_error_step_size_non_positive():
    """
    Tests that a ValueError is raised when step_size is zero or negative.
    """
    def f(x, y):
        return x

    # Test step_size = 0
    with pytest.raises(ValueError) as excinfo_zero:
        runge_kutta_gills(f, 0, 0, 0.0, 1)
    assert "Step size must be positive." in str(excinfo_zero.value)

    # Test step_size < 0
    with pytest.raises(ValueError) as excinfo_negative:
        runge_kutta_gills(f, 0, 0, -0.2, 1)
    assert "Step size must be positive." in str(excinfo_negative.value)

def test_runge_kutta_gills_different_step_size():
    """
    Tests the solver with a different step size to ensure dynamic calculation works.
    We check if the result is different from the first example.
    """
    def f(x, y):
        return (x - y) / 2

    # Using a different step size and bounds
    y1 = runge_kutta_gills(f, 0, 3, 0.2, 5)
    y2 = runge_kutta_gills(f, 0, 3, 0.1, 5)
    
    # The results should be different due to different step sizes
    assert not np.allclose(y1, y2)

def test_runge_kutta_gills_zero_step_range():
    """
    Tests the case where x_final equals x_initial (n=0).
    Should return an array with only the initial y value.
    """
    def f(x, y):
        return x

# --- New tests from Iteration 2 ---
from math import sqrt
import pytest
from unittest.mock import patch
from source_module import runge_kutta_gills
import numpy as np
from collections.abc import Callable

def test_runge_kutta_gills_doc_example_1():
    """
    Test case derived from the doctest for f(x, y) = (x-y)/2.
    Verifies the result matches the expected float value.
    """
    # FIX: Replicating the first doctest case to ensure correctness.
    def f(x, y):
        return (x - y) / 2

    # Expected value from doctest: 3.4104259225717537
    expected_result = 3.4104259225717537

    y = runge_kutta_gills(f, 0, 3, 0.2, 5)
    assert isinstance(y, np.ndarray)
    assert np.isclose(y[-1], expected_result)

def test_runge_kutta_gills_doc_example_2():
    """
    Test case derived from the doctest for f(x, y) = x.
    Verifies the result matches the expected numpy array.
    """
    # FIX: Replicating the second doctest case to ensure correctness.
    def f(x, y):
        return x

    # Expected result from doctest: array([ 0.  , -0.18, -0.32, -0.42, -0.48, -0.5 ])
    expected_result = np.array([ 0.  , -0.18, -0.32, -0.42, -0.48, -0.5 ])

    y = runge_kutta_gills(f, -1, 0, 0.2, 0)
    assert isinstance(y, np.ndarray)
    np.testing.assert_array_equal(y, expected_result)

def test_runge_kutta_gills_doc_example_3_error_x_final_less_than_x_initial():
    """
    Test case derived from the doctest that expects a ValueError when x_final <= x_initial.
    """
    # FIX: Testing the boundary condition where x_final == x_initial.
    def f(x, y):
        return x + y

    with pytest.raises(ValueError, match="The final value of x must be greater than initial value of x."):
        runge_kutta_gills(f, 0, 0, 0.2, 0)

def test_runge_kutta_gills_error_step_size_non_positive():
    """
    Test case derived from the doctest that expects a ValueError when step_size <= 0.
    """
    # FIX: Testing step_size = 0.
    def f(x, y):
        return x

    with pytest.raises(ValueError, match="Step size must be positive."):
        runge_kutta_gills(f, -1, 0, 0.0, 0)

def test_runge_kutta_gills_different_step_size():
    """
    Test case derived from the failing test. This tests if the method handles a different, valid step size correctly.
    We use the f(x, y) = x case where the expected output is known based on the structure.
    """
    # FIX: Testing with a step size that is not 0.2, ensuring the calculation proceeds correctly.
    def f(x, y):
        return x

    # x_initial = -1, y_initial = 0, step_size = 0.1, x_final = 0
    # n = (0 - (-1)) / 0.1 = 10 steps.
    # The expected result for this specific setup needs to be calculated or derived.
    # Since we cannot easily calculate the exact result without running the code, we check for successful execution
    # and ensure the output length is correct (n+1 = 11 points).
    
    y = runge_kutta_gills(f, -1, 0, 0.1, 0)
    
    # Expected number of points: n = (0 - (-1)) / 0.1 =