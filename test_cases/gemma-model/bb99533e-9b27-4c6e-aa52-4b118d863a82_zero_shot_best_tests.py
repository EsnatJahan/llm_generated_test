import pytest
from source_module import method_2, make_points, f

def test_method_2_positive_integration():
    """Test method_2 with a standard positive integration range [0, 2] and steps=10."""
    # Expected value from doctest: round(method_2([0, 2], 10), 10) == 2.6666666667
    result = method_2([0, 2], 10)
    assert round(result, 10) == 2.6666666667

def test_method_2_negative_integration():
    """Test method_2 with a reversed integration range [2, 0] and steps=10."""
    # Expected value from doctest: round(method_2([2, 0], 10), 10) == -0.2666666667
    result = method_2([2, 0], 10)
    assert round(result, 10) == -0.2666666667

def test_method_2_negative_bounds():
    """Test method_2 with negative bounds [-2, -1] and steps=10."""
    # Expected value from doctest: round(method_2([-2, -1], 10), 10) == 2.172
    result = method_2([-2, -1], 10)
    assert round(result, 10) == 2.172

def test_method_2_unit_interval():
    """Test method_2 for a unit interval [0, 1] and steps=10."""
    # Expected value from doctest: round(method_2([0, 1], 10), 10) == 0.3333333333
    result = method_2([0, 1], 10)
    assert round(result, 10) == 0.3333333333

def test_method_2_high_resolution_standard():
    """Test method_2 with a standard range [0, 2] and high steps=100."""
    # Expected value from doctest: round(method_2([0, 2], 100), 10) == 2.5621226667
    result = method_2([0, 2], 100)
    assert round(result, 10) == 2.5621226667

def test_method_2_high_resolution_unit():
    """Test method_2 with a unit range [0, 1] and high steps=1000."""
    # Expected value from doctest: round(method_2([0, 1], 1000), 10) == 0.3320026653
    result = method_2([0, 1], 1000)
    assert round(result, 10) == 0.3320026653

def test_method_2_zero_steps_raises_error():
    """Test that method_2 raises ZeroDivisionError when steps is zero."""
    with pytest.raises(ZeroDivisionError, match="Number of steps must be greater than zero"):
        method_2([0, 2], 0)

def test_method_2_negative_steps_raises_error():
    """Test that method_2 raises ZeroDivisionError when steps is negative."""
    with pytest.raises(ZeroDivisionError, match="Number of steps must be greater than zero"):
        method_2([0, 2], -10)

def test_make_points_standard_step():
    """Test make_points generator for a standard step size."""
    a, b = 0, 1
    h = 0.5
    points = list(make_points(a, b, h))
    # Expected points: 0.0, 0.5
    assert points == [0.0, 0.5]

def test_make_points_small_step():
    """Test make_points generator for a small step size."""
    a, b = 0, 1
    h = 0.25

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import method_2, make_points, f

# FIX: Test case derived directly from the doctest for [0, 2, 4] and steps=10.
def test_method_2_doctest_case_1():
    """Tests method_2 with boundary [0, 2, 4] and steps=10, matching the doctest."""
    # Expected value: round(method_2([0, 2, 4], 10), 10) == 2.6666666667
    result = method_2([0, 2, 4], 10)
    assert round(result, 10) == 2.6666666667

# FIX: Test case derived directly from the doctest for [2, 0] and steps=10.
def test_method_2_doctest_case_2():
    """Tests method_2 with boundary [2, 0] and steps=10, matching the doctest."""
    # Expected value: round(method_2([2, 0], 10), 10) == -0.2666666667
    result = method_2([2, 0], 10)
    assert round(result, 10) == -0.2666666667

# FIX: Test case derived directly from the doctest for [-2, -1] and steps=10.
def test_method_2_doctest_case_3():
    """Tests method_2 with boundary [-2, -1] and steps=10, matching the doctest."""
    # Expected value: round(method_2([-2, -1], 10), 10) == 2.172
    result = method_2([-2, -1], 10)
    assert round(result, 10) == 2.172

# FIX: Test case derived directly from the doctest for [0, 1] and steps=10.
def test_method_2_doctest_case_4():
    """Tests method_2 with boundary [0, 1] and steps=10, matching the doctest."""
    # Expected value: round(method_2([0, 1], 10), 10) == 0.3333333333
    result = method_2([0, 1], 10)
    assert round(result, 10) == 0.3333333333

# FIX: Test case derived directly from the doctest for [0, 2] and steps=10.
def test_method_2_doctest_case_5():
    """Tests method_2 with boundary [0, 2] and steps=10, matching the doctest."""
    # Expected value: round(method_2([0, 2], 10), 10) == 2.6666666667
    result = method_2([0, 2], 10)
    assert round(result, 10) == 2.6666666667

# FIX: Test case derived directly from the doctest for [0, 2] and steps=100.
def test_method_2_doctest_case_6():
    """Tests method_2 with boundary [0, 2] and steps=100, matching the doctest."""
    # Expected value: round(method_2([0, 2], 100), 10) == 2.5621226667
    result = method_2([0, 2], 100)
    assert round(result, 10) == 2.5621226667

# FIX: Test case derived directly from the doctest for [0, 1] and steps=1000.
def test_method_2_doctest_case_7():
    """Tests method_2 with boundary [0, 1] and steps=1000, matching the doctest."""
    # Expected value: round(method_2([0, 1], 1000), 10) == 0.33200