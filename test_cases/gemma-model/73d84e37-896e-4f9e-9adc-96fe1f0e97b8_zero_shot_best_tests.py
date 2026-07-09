from matplotlib import pyplot
from __future__ import annotations
import pytest
from source_module import BezierCurve
from scipy.special import comb

def test_bezier_curve_init_degree():
    """Test initialization sets the degree correctly based on the number of control points."""
    points = [(0, 0), (1, 0), (2, 0), (3, 0)]  # 4 points -> degree 3
    curve = BezierCurve(points)
    assert curve.list_of_points == points
    assert curve.degree == 3

def test_bezier_curve_init_single_point():
    """Test initialization for a single control point (degree 0)."""
    points = [(5.0, 10.0)]  # 1 point -> degree 0
    curve = BezierCurve(points)
    assert curve.list_of_points == points
    assert curve.degree == 0

def test_basis_function_at_t_zero():
    """Test basis_function at t=0, expecting the first control point's weights."""
    points = [(1.0, 1.0), (1.0, 2.0)]  # Degree 1
    curve = BezierCurve(points)
    expected = [1.0, 0.0]
    result = curve.basis_function(0.0)
    assert [float(x) for x in result] == expected

def test_basis_function_at_t_one():
    """Test basis_function at t=1, expecting the last control point's weights."""
    points = [(1.0, 1.0), (1.0, 2.0)]  # Degree 1
    curve = BezierCurve(points)
    expected = [0.0, 1.0]
    result = curve.basis_function(1.0)
    assert [float(x) for x in result] == expected

def test_basis_function_at_t_half():
    """Test basis_function at t=0.5 for a degree 1 curve."""
    points = [(0.0, 0.0), (10.0, 10.0)]  # Degree 1
    curve = BezierCurve(points)
    # For degree 1: B0(t) = 1-t, B1(t) = t
    # At t=0.5: B0(0.5) = 0.5, B1(0.5) = 0.5
    expected = [0.5, 0.5]
    result = curve.basis_function(0.5)
    assert [float(x) for x in result] == expected

def test_basis_function_degree_2():
    """Test basis_function for a degree 2 curve."""
    points = [(0.0, 0.0), (1.0, 0.0), (2.0, 0.0)]  # Degree 2
    curve = BezierCurve(points)
    # Degree 2: B0(t) = (1-t)^2, B1(t) = 2t(1-t), B2(t) = t^2
    
    # Test t=0
    # B0(0)=1, B1(0)=0, B2(0)=0 -> [1.0, 0.0, 0.0]
    result_0 = curve.basis_function(0.0)
    assert [float(x) for x in result_0] == [1.0, 0.0, 0.0]

    # Test t=1
    # B0(1)=0, B1(1)=0, B2(1)=1 -> [0.0, 0.0, 1.0]
    result_1 = curve.basis_function(1.0)
    assert [float(x) for x in result_1] == [0.0, 0.0, 1.0]

    # Test t=0.5
    # B0(0.5)=0.25, B1(0.5)=0.5, B2(0.5)=0.25. Sum = 1.0
    result_05 = curve.basis_function(0.5)
    assert abs(sum(result_05) - 1.0) < 1e-5

# --- New tests from Iteration 2 ---
from matplotlib import pyplot
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import BezierCurve
from scipy.special import comb

def test_bezier_curve_basis_function_edge_cases():
    """
    Test basis_function for boundary conditions t=0 and t=1, ensuring coverage of
    the documented behavior and boundary checks.
    """
    # FIX: Testing t=0 and t=1 explicitly to cover boundary conditions mentioned in docs.
    curve = BezierCurve([(1.0, 1.0), (1.0, 2.0)])
    
    # Test t=0
    # Expected: [comb(d, 0)*(1-0)^d * 0^0, comb(d, 1)*(1-0)^(d-1) * 0^1, ...]
    # For degree=1: [comb(1, 0)*(1)^1 * 0^0, comb(1, 1)*(1)^0 * 0^1] -> [1.0, 0.0]
    result_t0 = [float(x) for x in curve.basis_function(0)]
    assert result_t0 == [1.0, 0.0]

    # Test t=1
    # Expected: [comb(d, 0)*(0)^d * 1^0, comb(d, 1)*(0)^(d-1) * 1^1, ...]
    # For degree=1: [comb(1, 0)*(0)^1 * 1^0, comb(1, 1)*(0)^0 * 1^1] -> [0.0, 1.0]
    result_t1 = [float(x) for x in curve.basis_function(1)]
    assert result_t1 == [0.0, 1.0]

def test_bezier_curve_function_at_endpoints():
    """
    Test bezier_curve_function at t=0 and t=1 to verify endpoint behavior,
    covering lines 66-68 (implicit in doc tests).
    """
    # FIX: Verifying the documented behavior for t=0 and t=1.
    curve = BezierCurve([(1.0, 1.0), (1.0, 2.0)])
    
    # Test t=0
    # Expected: (1.0, 1.0)
    result_t0 = curve.bezier_curve_function(0)
    assert result_t0 == (1.0, 1.0)

    # Test t=1
    # Expected: (1.0, 2.0)
    result_t1 = curve.bezier_curve_function(1)
    assert result_t1 == (1.0, 2.0)

def test_bezier_curve_function_at_midpoint():
    """
    Test bezier_curve_function at t=0.5 to check intermediate calculation logic.
    This covers the general case for the curve evaluation.
    """
    # FIX: Testing a midpoint value to ensure the summation logic in bezier_curve_function is correct.
    curve = BezierCurve([(0.0, 0.0), (10.0, 10.0)]) # Degree 1, line from (0,0) to (10,10)
    
    # For degree 1, basis functions at t=0.5 are [0.5, 0.5]
    # x = 0.5 * 0.0 + 0.5 * 10.0 = 5.0
    # y = 0.5 * 0.0 + 0.5 * 10.0 = 5.0
    expected = (5.0, 5.0)
    result = curve.bezier_curve_function(0.5)
    assert result == expected

def test_bezier_curve_degree_1_linear_interpolation():
    """
    Test a simple linear case (Degree 1) to ensure it behaves like linear interpolation.
    This covers the degree calculation and basic function evaluation.
    """
    # FIX: Testing a degree 1 curve explicitly.
    curve = BezierCurve([(0.0, 0.0), (10.0, 20.0)]) # Line from (0,0) to (10,20)
    
    # Test t=0.5. Expected midpoint: (5.0, 10.0