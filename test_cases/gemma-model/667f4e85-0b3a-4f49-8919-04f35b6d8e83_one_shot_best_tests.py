import pytest
import numpy as np
from source_module import runge_kutta_fehlberg_45
from collections.abc import Callable

def test_rkf45_known_value_1_plus_y_squared():
    """
    Tests runge_kutta_fehlberg_45 with f(x, y) = 1 + y^2, checking against the documented result for y[1].
    """
    def f(x, y):
        return 1 + y**2

    # Expected value for y[1] is tan(0.2) = 0.2027100937470787
    expected_y1 = 0.2027100937470787
    result = runge_kutta_fehlberg_45(f, 0, 0, 0.2, 1)
    assert len(result) > 1
    assert np.isclose(result[1], expected_y1)

def test_rkf45_known_value_x():
    """
    Tests runge_kutta_fehlberg_45 with f(x, y) = x, checking against the documented result for y[1].
    """
    def f(x, y):
        return x

    # Expected value for y[1] is -0.18000000000000002
    expected_y1 = -0.18000000000000002
    result = runge_kutta_fehlberg_45(f, -1, 0, 0.2, 0)
    assert len(result) > 1
    assert np.isclose(result[1], expected_y1)

def test_rkf45_known_value_x_plus_y():
    """
    Tests runge_kutta_fehlberg_45 with f(x, y) = x + y.
    """
    def f(x, y):
        return x + y

    # Test case where x_final < x_initial should raise ValueError
    with pytest.raises(ValueError, match="The final value of x must be greater than initial value of x."):
        runge_kutta_fehlberg_45(f, 0, 0, 0.2, -1)

    # Test case where step_size <= 0 should raise ValueError
    with pytest.raises(ValueError, match="Step size must be positive."):
        runge_kutta_fehlberg_45(f, 0, 0, 0, 1)
    with pytest.raises(ValueError, match="Step size must be positive."):
        runge_kutta_fehlberg_45(f, 0, 0, -0.1, 1)

def test_rkf45_integer_step_and_simple_function():
    """
    Tests the method with an integer step size and a simple linear ODE (f(x, y) = y).
    The analytical solution for dy/dx = y is y(x) = y_initial * exp(x - x_initial).
    """
    def f(x, y):
        return y

    x_initial = 0.0
    y_initial = 1.0
    step_size = 0.1
    x_final = 1.0

    result = runge_kutta_fehlberg_45(f, x_initial, y_initial, step_size, x_final)

    # Check dimensions: n = (1.0 - 0.0) / 0.1 = 10 steps, so n+1 = 11 points
    assert len(result) == 11
    assert result[0] == y_initial

    # Check that y increases (since f(x,y)=y, y should grow exponentially)
    assert result[1] > y_initial

def test_rkf45_step_size_boundary_condition():
    """
    Tests the boundary condition where x_final is infinitesimally larger than x_initial,
    which should result in a single step calculation (n=1).
    """
    def f(x, y):
        return x + y

    x_initial = 0.0
    y_initial = 0.0