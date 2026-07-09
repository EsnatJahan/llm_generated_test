from __future__ import annotations
import pytest
from source_module import wheatstone_solver

def test_wheatstone_solver_normal_case_1():
    """Test the wheatstone_solver with positive resistances resulting in a clean float."""
    # Based on doctest: wheatstone_solver(resistance_1=2, resistance_2=4, resistance_3=5) == 10.0
    result = wheatstone_solver(resistance_1=2, resistance_2=4, resistance_3=5)
    assert result == 10.0

def test_wheatstone_solver_normal_case_2_floating_point():
    """Test the wheatstone_solver with resistances resulting in a floating-point result."""
    # Based on doctest: wheatstone_solver(resistance_1=356, resistance_2=234, resistance_3=976) == 641.5280898876405
    expected = 641.5280898876405
    result = wheatstone_solver(resistance_1=356, resistance_2=234, resistance_3=976)
    assert result == pytest.approx(expected)

def test_wheatstone_solver_edge_case_small_positive_values():
    """Test the solver with small positive resistance values."""
    # Test case: R1=1, R2=2, R3=3. Expected: (2/1) * 3 = 6.0
    result = wheatstone_solver(resistance_1=1.0, resistance_2=2.0, resistance_3=3.0)
    assert result == 6.0

def test_wheatstone_solver_edge_case_equal_resistances():
    """Test the solver when R1 equals R2."""
    # Test case: R1=5, R2=5, R3=10. Expected: (5/5) * 10 = 10.0
    result = wheatstone_solver(resistance_1=5.0, resistance_2=5.0, resistance_3=10.0)
    assert result == 10.0

def test_wheatstone_solver_boundary_condition_zero_resistance_1():
    """Test that ValueError is raised when resistance_1 is zero."""
    with pytest.raises(ValueError, match="All resistance values must be positive"):
        wheatstone_solver(resistance_1=0, resistance_2=4, resistance_3=5)

def test_wheatstone_solver_boundary_condition_zero_resistance_2():
    """Test that ValueError is raised when resistance_2 is zero."""
    with pytest.raises(ValueError, match="All resistance values must be positive"):
        wheatstone_solver(resistance_1=2, resistance_2=0, resistance_3=5)

def test_wheatstone_solver_boundary_condition_zero_resistance_3():
    """Test that ValueError is raised when resistance_3 is zero."""
    with pytest.raises(ValueError, match="All resistance values must be positive"):
        wheatstone_solver(resistance_1=2, resistance_2=4, resistance_3=0)

def test_wheatstone_solver_boundary_condition_negative_resistance_1():
    """Test that ValueError is raised when resistance_1 is negative."""
    with pytest.raises(ValueError, match="All resistance values must be positive"):
        wheatstone_solver(resistance_1=-2, resistance_2=4, resistance_3=5)

def test_wheatstone_solver_boundary_condition_negative_resistance_2():
    """Test that ValueError is raised when resistance_2 is negative."""
    with pytest.raises(ValueError, match="All resistance values must be positive"):
        wheatstone_solver(resistance_1=2, resistance_2=-1, resistance_3=5)

def test_wheatstone_solver_boundary_condition_negative_resistance_3():
    """Test that ValueError is raised when resistance_3 is negative."""
    with pytest.raises(ValueError, match="All resistance values must be positive"):
        wheatstone_solver(resistance_1=2, resistance_2=4, resistance_3=-5)