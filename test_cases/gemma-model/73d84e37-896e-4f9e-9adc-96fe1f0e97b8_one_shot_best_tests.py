from matplotlib import pyplot
from __future__ import annotations
import pytest
from scipy.special import comb
from source_module import BezierCurve

def test_bezier_curve_init_degree():
    """Test initialization sets the degree correctly based on control points."""
    # 2 points -> degree 1 (line segment)
    curve1 = BezierCurve([(0, 0), (1, 1)])
    assert curve1.degree == 1

    # 4 points -> degree 3 (cubic)
    curve2 = BezierCurve([(0, 0), (1, 0), (1, 1), (0, 1)])
    assert curve2.degree == 3

    # 1 point -> degree 0 (a single point)
    curve3 = BezierCurve([(5, 5)])
    assert curve3.degree == 0

def test_basis_function_at_t_zero():
    """Test basis_function at t=0, expecting the first control point's coordinates."""
    curve = BezierCurve([(10.0, 20.0), (30.0, 40.0)])
    # Expected: [comb(1, 0)*(1-0)^1 * 0^0, comb(1, 1)*(1-0)^0 * 0^1] -> [1 * 1 * 1, 1 * 1 * 0] -> [1.0, 0.0]
    # Wait, the doctest implies the basis function returns weights, not coordinates.
    # Let's re-read the docstring: "returns the x, y values of basis function at time t"
    # The doctest shows: [1.0, 0.0] for t=0 on [(1,1), (1,2)] (Degree 1)
    # For degree 1, points P0=(1,1), P1=(1,2).
    # i=0: comb(1, 0) * (1-0)^1 * 0^0 = 1 * 1 * 1 = 1.0
    # i=1: comb(1, 1) * (1-0)^0 * 0^1 = 1 * 1 * 0 = 0.0
    expected = [1.0, 0.0]
    result = curve.basis_function(0.0)
    assert [float(x) for x in result] == expected

def test_basis_function_at_t_one():
    """Test basis_function at t=1, expecting the last control point's coordinates."""
    curve = BezierCurve([(1.0, 1.0), (1.0, 2.0)])
    # For degree 1, points P0=(1,1), P1=(1,2).
    # i=0: comb(1, 0) * (1-1)^1 * 1^0 = 1 * 0 * 1 = 0.0
    # i=1: comb(1, 1) * (1-1)^0 * 1^1 = 1 * 1 * 1 = 1.0
    expected = [0.0, 1.0]
    result = curve.basis_function(1.0)
    assert [float(x) for x in result] == expected

def test_basis_function_at_t_half():
    """Test basis_function at t=0.5 for a simple quadratic curve."""
    curve = BezierCurve([(0.0, 0.0), (10.0, 0.0), (5.0, 10.0)]) # Degree 2
    t = 0.5
    # Degree = 2.
    # i=0: comb(2, 0) * (0.5)^2 * (0.5)^0 = 1 * 0.25 * 1 = 0.25
    # i=1: comb(2, 1) * (0.5)^1 * (0.5)^1 = 2 * 0.5 * 0.5 = 0.5
    # i=2: comb(2, 2) * (0.5)^0 * (0.5)^2 = 1 * 1 * 0.25 = 0.25
    # Sum = 0.25 + 0.5 + 0.25 = 1.0

# --- New tests from Iteration 2 ---
from matplotlib import pyplot
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import BezierCurve
from scipy.special import comb

def test_bezier_curve_init_degree():
    """Test initialization of BezierCurve correctly sets the degree."""
    # FIX: Ensure initialization correctly calculates degree based on control points count.
    curve = BezierCurve([(0, 0), (1, 0), (2, 0), (3, 0)])
    assert curve.degree == 3

def test_basis_function_at_t_zero():
    """Test basis_function at t=0, verifying against doctest."""
    # FIX: Verify the behavior at t=0 matches the documented expectation.
    curve = BezierCurve([(1, 1), (1, 2)])
    expected = [1.0, 0.0]
    result = [float(x) for x in curve.basis_function(0)]
    assert result == expected

def test_basis_function_at_t_one():
    """Test basis_function at t=1, verifying against doctest."""
    # FIX: Verify the behavior at t=1 matches the documented expectation.
    curve = BezierCurve([(1, 1), (1, 2)])
    expected = [0.0, 1.0]
    result = [float(x) for x in curve.basis_function(1)]
    assert result == expected

def test_basis_function_at_t_half():
    """Test basis_function at t=0.5, checking calculation logic."""
    # FIX: Test a non-boundary value (t=0.5) to ensure the combination formula works.
    curve = BezierCurve([(0, 0), (10, 0)]) # Degree 1
    # For degree 1, basis functions are: comb(1, 0)*(1-t)^1 * t^0 = 1-t, and comb(1, 1)*t^1 * (1-t)^0 = t
    # At t=0.5: basis_function(0.5) should be [0.5, 0.5]
    expected = [0.5, 0.5]
    result = [float(x) for x in curve.basis_function(0.5)]
    assert result == expected

def test_bezier_curve_function_at_t_zero():
    """Test bezier_curve_function at t=0, verifying against doctest."""
    # FIX: Verify the curve function starts at the first control point.
    curve = BezierCurve([(1, 1), (1, 2)])
    expected = (1.0, 1.0)
    result = curve.bezier_curve_function(0)
    assert result == expected

def test_bezier_curve_function_at_t_one():
    """Test bezier_curve_function at t=1, verifying against doctest."""
    # FIX: Verify the curve function ends at the last control point.
    curve = BezierCurve([(1, 1), (1, 2)])
    expected = (1.0, 2.0)
    result = curve.bezier_curve_function(1)
    assert result == expected

def test_bezier_curve_function_at_t_half():
    """Test bezier_curve_function at t=0.5, checking interpolation logic."""
    # FIX: Test interpolation at t=0.5.
    curve = BezierCurve([(0, 0), (10, 0)]) # Degree 1
    # Basis at t=0.5 is [0.5, 0.5].
    # X = 0.5 * 0 + 0.5 * 10 = 5.0
    # Y = 0.5 * 0 + 0.5 * 0 = 0.0
    expected = (5.0, 0.0)
    result = curve.bezier_curve_function(0.5)
    assert result == expected

def test_bezier_curve_function_with_three_points():
    """Test bezier_curve_function with three control points to ensure summation logic is correct."""
    # FIX: Test with degree 2 (3 points) to check the full summation logic.
    # Control points: P0=(0,0), P1=(1,0), P2=(2,0)