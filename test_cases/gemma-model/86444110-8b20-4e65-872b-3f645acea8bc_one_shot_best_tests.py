from __future__ import annotations
import pytest
from source_module import wheatstone_solver

def test_wheatstone_solver_normal_case_1():
    """Test the function with positive, standard resistance values based on doctest."""
    # wheatstone_solver(resistance_1=2, resistance_2=4, resistance_3=5) -> 10.0
    result = wheatstone_solver(resistance_1=2, resistance_2=4, resistance_3=5)
    assert result == 10.0

def test_wheatstone_solver_normal_case_2():
    """Test the function with larger resistance values based on known correct value."""
    # wheatstone_solver(resistance_1=356, resistance_2=234, resistance_3=976) -> 641.5280898876405
    expected = 641.5280898876405
    result = wheatstone_solver(resistance_1=356, resistance_2=234, resistance_3=976)
    assert result == pytest.approx(expected)

def test_wheatstone_solver_result_type():
    """Test that the function returns a float."""
    result = wheatstone_solver(resistance_1=1.0, resistance_2=2.0, resistance_3=3.0)
    assert isinstance(result, float)

def test_wheatstone_solver_edge_case_zero_resistance_1():
    """Test that ValueError is raised when resistance_1 is zero."""
    with pytest.raises(ValueError, match="All resistance values must be positive"):
        wheatstone_solver(resistance_1=0, resistance_2=1, resistance_3=1)

def test_wheatstone_solver_edge_case_zero_resistance_2():
    """Test that ValueError is raised when resistance_2 is zero."""
    with pytest.raises(ValueError, match="All resistance values must be positive"):
        wheatstone_solver(resistance_1=1, resistance_2=0, resistance_3=1)

def test_wheatstone_solver_edge_case_zero_resistance_3():
    """Test that ValueError is raised when resistance_3 is zero."""
    with pytest.raises(ValueError, match="All resistance values must be positive"):
        wheatstone_solver(resistance_1=1, resistance_2=1, resistance_3=0)

def test_wheatstone_solver_edge_case_negative_resistance_1():
    """Test that ValueError is raised when resistance_1 is negative."""
    with pytest.raises(ValueError, match="All resistance values must be positive"):
        wheatstone_solver(resistance_1=-1, resistance_2=1, resistance_3=1)

def test_wheatstone_solver_edge_case_negative_resistance_2():
    """Test that ValueError is raised when resistance_2 is negative."""
    with pytest.raises(ValueError, match="All resistance values must be positive"):
        wheatstone_solver(resistance_1=1, resistance_2=-1, resistance_3=1)

def test_wheatstone_solver_edge_case_negative_resistance_3():
    """Test that ValueError is raised when resistance_3 is negative."""
    with pytest.raises(ValueError, match="All resistance values must be positive"):
        wheatstone_solver(resistance_1=1, resistance_2=1, resistance_3=-1)