import pytest
import random
from source_module import Point, estimate_pi

def test_point_initialization():
    """Test the initialization of the Point class."""
    p = Point(x=1.0, y=2.0)
    assert p.x == 1.0
    assert p.y == 2.0

def test_is_in_unit_circle_inside():
    """Test is_in_unit_circle for a point strictly inside the unit circle."""
    p = Point(x=0.5, y=0.5)
    assert p.is_in_unit_circle() is True

def test_is_in_unit_circle_on_boundary():
    """Test is_in_unit_circle for a point exactly on the unit circle (x^2 + y^2 = 1)."""
    # Point (1, 0)
    p1 = Point(x=1.0, y=0.0)
    assert p1.is_in_unit_circle() is True
    # Point (0, 1)
    p2 = Point(x=0.0, y=1.0)
    assert p2.is_in_unit_circle() is True
    # Point (sqrt(0.5), sqrt(0.5)) -> 0.5 + 0.5 = 1
    p3 = Point(x=0.70710678, y=0.70710678)
    assert p3.is_in_unit_circle() is True

def test_is_in_unit_circle_outside():
    """Test is_in_unit_circle for a point outside the unit circle."""
    p = Point(x=2.0, y=0.0)
    assert p.is_in_unit_circle() is False
    p_far = Point(x=1.1, y=1.0) # 1.21 + 1 = 2.21 > 1
    assert p_far.is_in_unit_circle() is False

def test_random_unit_square_generates_valid_point():
    """Test that random_unit_square generates a Point object with float coordinates in [0, 1)."""
    p = Point.random_unit_square()
    assert isinstance(p, Point)
    assert 0.0 <= p.x < 1.0
    assert 0.0 <= p.y < 1.0

def test_estimate_pi_raises_value_error_for_zero_simulations():
    """Test that estimate_pi raises ValueError when number_of_simulations is less than 1."""
    with pytest.raises(ValueError, match="At least one simulation is necessary to estimate PI."):
        estimate_pi(0)

def test_estimate_pi_returns_float_and_is_positive():
    """Test that estimate_pi returns a float and a positive value for a reasonable number of simulations."""
    # Use a large number of simulations to ensure statistical convergence is somewhat representative
    simulations = 100000
    result = estimate_pi(simulations)
    
    assert isinstance(result, float)
    # Since the probability P is between 0 and 1/4 * PI, the estimate should be positive.
    assert result > 0.0
    # For 100k simulations, the result should be reasonably close to PI (~3.14159)
    assert 3.0 < result < 3.3

def test_estimate_pi_behavior_with_many_simulations():
    """Test that increasing the number of simulations generally leads to a result closer to PI."""
    # We cannot assert exact equality due to randomness, but we can check that increasing N
    # tends to move the result towards the true value.
    
    N1 = 1000
    N2 = 100000
    
    # Run multiple times to account for randomness
    results_n1 = [estimate_pi(N1) for _ in range(5)]
    results_n2 = [estimate_pi(N2) for _ in range(5)]
    
    # Check if the average result for N2 is closer to PI than N1
    avg_n1 = sum(results_n1) / len(results_n1)