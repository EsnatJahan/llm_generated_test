import pytest
from source_module import floor
import math

def test_floor_positive_integer():
    """Test floor function with a positive integer."""
    assert floor(5.0) == 5

def test_floor_positive_float_less_than_integer():
    """Test floor function with a positive float less than an integer."""
    assert floor(4.9) == 4

def test_floor_positive_float_greater_than_integer():
    """Test floor function with a positive float greater than an integer."""
    assert floor(4.1) == 4

def test_floor_negative_integer():
    """Test floor function with a negative integer."""
    assert floor(-5.0) == -5

def test_floor_negative_float_greater_than_integer():
    """Test floor function with a negative float greater than an integer."""
    # math.floor(-3.1) is -4
    assert floor(-3.1) == -4

def test_floor_negative_float_less_than_integer():
    """Test floor function with a negative float less than an integer."""
    # math.floor(-3.9) is -4
    assert floor(-3.9) == -4

def test_floor_zero():
    """Test floor function with zero."""
    assert floor(0.0) == 0

def test_floor_negative_zero():
    """Test floor function with negative zero (-0.0)."""
    # Based on doctest, floor(-0.0) should equal math.floor(-0.0) which is -0.
    # Since the return type is int, -0.0 should be represented as 0 in standard Python int conversion,
    # but we test against the expected behavior derived from math.floor.
    # int(-0.0) is 0.
    assert floor(-0.0) == 0

def test_floor_boundary_case_exact_integer():
    """Test floor function when input is exactly an integer."""
    assert floor(10.0) == 10
    assert floor(-10.0) == -10

def test_floor_boundary_case_just_below_integer():
    """Test floor function when input is just below an integer."""
    assert floor(3.9999999999999996) == 3

def test_floor_boundary_case_just_above_integer():
    """Test floor function when input is just above an integer."""
    assert floor(4.0000000000000004) == 4