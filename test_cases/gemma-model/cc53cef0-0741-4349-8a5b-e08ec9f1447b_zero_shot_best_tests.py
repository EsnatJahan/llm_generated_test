import pytest
from source_module import Point, estimate_pi

def test_point_initialization():
    """Test the initialization of the Point class."""
    p = Point(x=1.0, y=2.0)
    assert p.x == 1.0
    assert p.y == 2.0

def test_point_is_in_unit_circle_inside():
    """Test is_in_unit_circle for a point strictly inside the unit circle."""
    p = Point(x=0.5, y=0.5)
    assert p.is_in_unit_circle() is True

def test_point_is_in_unit_circle_on_boundary():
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

def test_point_is_in_unit_circle_outside():
    """Test is_in_unit_circle for a point outside the unit circle."""
    p = Point(x=2.0, y=0.0)
    assert p.is_in_unit_circle() is False
    p_far = Point(x=1.1, y=1.0) # 1.21 + 1.0 = 2.21 > 1
    assert p_far.is_in_unit_circle() is False

def test_point_is_in_unit_circle_origin():
    """Test is_in_unit_circle for the origin (0, 0)."""
    p = Point(x=0.0, y=0.0)
    assert p.is_in_unit_circle() is True

def test_random_unit_square_generates_valid_point():
    """Test that random_unit_square returns a Point object with coordinates in [0, 1)."""
    # Since this relies on random, we test structure and bounds, not exact values.
    p = Point.random_unit_square()
    assert isinstance(p, Point)
    assert 0.0 <= p.x < 1.0
    assert 0.0 <= p.y < 1.0

def test_estimate_pi_raises_value_error_for_zero_simulations():
    """Test that estimate_pi raises ValueError when number_of_simulations is less than 1."""
    with pytest.raises(ValueError, match="At least one simulation is necessary to estimate PI."):
        estimate_pi(0)

def test_estimate_pi_returns_plausible_value_for_large_simulations():
    """
    Test estimate_pi with a large number of simulations.
    Since the result is probabilistic, we check if it's within a reasonable range
    (e.g., 2.0 to 3.0 for a large N).
    """
    N = 100000
    # We expect the result to be close to PI (~3.14159)
    estimate = estimate_pi(N)
    
    # Check if the result is positive and within a reasonable bound for a large N
    assert estimate > 0.0
    # For N=100000, the expected error margin should be relatively small.
    assert 2.5 < estimate < 3.5

def test_estimate_pi_behavior_with_small_simulations():
    """
    Test estimate_pi with a very small number of simulations.
    Since the result is highly stochastic, we test that it returns a float
    and doesn't crash, even if the estimate is poor.
    """
    N = 10
    estimate = estimate_pi(N)