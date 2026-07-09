import pytest
import numpy as np
from source_module import runge_kutta_fehlberg_45
from collections.abc import Callable

def test_rkf45_standard_case_quadratic_ode():
    """
    Tests the rkf45 solver with the ODE y' = 1 + y^2, verifying the known result for y[1].
    """
    def f(x, y):
        return 1 + y**2

    # Expected value derived from doctest: tan(0.2)
    expected_y1 = 0.2027100937470787
    
    y_solution = runge_kutta_fehlberg_45(f, 0, 0, 0.2, 1)
    
    assert isinstance(y_solution, np.ndarray)
    assert len(y_solution) == 6  # n = (1 - 0) / 0.2 = 5. n+1 = 6 points (y[0] to y[5])
    assert np.isclose(y_solution[1], expected_y1)

def test_rkf45_linear_ode_x_derivative():
    """
    Tests the rkf45 solver with the ODE y' = x, verifying the known result for y[1].
    """
    def f(x, y):
        return x

    # Expected value derived from doctest: -0.18000000000000002
    expected_y1 = -0.18000000000000002
    
    y_solution = runge_kutta_fehlberg_45(f, -1, 0, 0.2, 0)
    
    assert isinstance(y_solution, np.ndarray)
    assert len(y_solution) == 6  # n = (0 - (-1)) / 0.2 = 5. n+1 = 6 points (y[0] to y[5])
    assert np.isclose(y_solution[1], expected_y1)

def test_rkf45_linear_ode_x_derivative_positive_start():
    """
    Tests the rkf45 solver with the ODE y' = x, starting at x=-1, step_size=0.2, x_final=0.
    """
    def f(x, y):
        return x

    y_solution = runge_kutta_fehlberg_45(f, -1, 0, 0.2, 0)
    
    # Check the length based on calculation: n = (0 - (-1)) / 0.2 = 5. Length should be 6.
    assert len(y_solution) == 6
    assert np.isclose(y_solution[1], -0.18000000000000002)

def test_rkf45_error_x_final_not_greater_than_x_initial():
    """
    Tests that a ValueError is raised when x_final is not strictly greater than x_initial.
    """
    def f(x, y):
        return x

    with pytest.raises(ValueError, match="The final value of x must be greater than initial value of x."):
        runge_kutta_fehlberg_45(f, 1.0, 0, 0.1, 1.0)

    with pytest.raises(ValueError, match="The final value of x must be greater than initial value of x."):
        runge_kutta_fehlberg_45(f, 1.0, 0, 0.1, 0.9)

def test_rkf45_error_step_size_non_positive():
    """
    Tests that a ValueError is raised when step_size is zero or negative.
    """
    def f(x, y):
        return x

    with pytest.raises(ValueError, match="Step size must be positive."):
        runge_kutta_fehlberg_45(f, 0, 0, 0.0, 1)