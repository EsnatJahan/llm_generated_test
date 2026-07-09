import pytest
from source_module import method_2, make_points, f

def test_method_2_known_values_positive_interval():
    """Tests method_2 with boundary [0, 2, 4] and steps=10, checking against doctest."""
    expected = 2.6666666667
    result = method_2([0, 2, 4], 10)
    assert round(result, 10) == expected

def test_method_2_known_values_negative_interval():
    """Tests method_2 with boundary [2, 0] and steps=10, checking against doctest."""
    expected = -0.2666666667
    result = method_2([2, 0], 10)
    assert round(result, 10) == expected

def test_method_2_known_values_negative_boundary():
    """Tests method_2 with boundary [-2, -1] and steps=10, checking against doctest."""
    expected = 2.172
    result = method_2([-2, -1], 10)
    assert round(result, 3) == expected

def test_method_2_known_values_unit_interval():
    """Tests method_2 with boundary [0, 1] and steps=10, checking against doctest."""
    expected = 0.3333333333
    result = method_2([0, 1], 10)
    assert round(result, 10) == expected

def test_method_2_known_values_standard_interval_high_steps():
    """Tests method_2 with boundary [0, 2] and steps=100, checking against doctest."""
    expected = 2.5621226667
    result = method_2([0, 2], 100)
    assert round(result, 10) == expected

def test_method_2_known_values_unit_interval_high_steps():
    """Tests method_2 with boundary [0, 1] and steps=1000, checking against doctest."""
    expected = 0.3320026653
    result = method_2([0, 1], 1000)
    assert round(result, 10) == expected

def test_method_2_zero_steps_raises_zero_division_error():
    """Tests that method_2 raises ZeroDivisionError when steps is zero."""
    with pytest.raises(ZeroDivisionError, match="Number of steps must be greater than zero"):
        method_2([0, 2], 0)

def test_method_2_negative_steps_raises_zero_division_error():
    """Tests that method_2 raises ZeroDivisionError when steps is negative."""
    with pytest.raises(ZeroDivisionError, match="Number of steps must be greater than zero"):
        method_2([0, 2], -10)

def test_make_points_standard_interval():
    """Tests make_points generates the correct sequence of points for a standard interval."""
    a, b = 0, 4
    h = 1.0
    points = list(make_points(a, b, h))
    # Expected points: 1, 2, 3
    assert points == [1.0, 2.0, 3.0]

def test_make_points_small_step():
    """Tests make_points with a small step size."""
    a, b = 0, 1
    h = 0.25
    points = list(make_points(a, b, h))
    # Expected points: 0.25, 0.5, 0.75
    assert points == [0.25, 0.5, 0.75]

def test_make_points_zero_length_interval():
    """Tests make_points when the interval length is zero (a=b)."""
    a, b = 5, 5
    h = 1.0
    points = list(make_points(a, b, h))
    # The loop condition `while x < (b - h)` becomes `while x < 4.0`, which is false if x starts at 6.0.