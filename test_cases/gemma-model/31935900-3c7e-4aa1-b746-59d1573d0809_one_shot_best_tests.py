import pytest
from source_module import ceil
import math

def test_ceil_positive_integer():
    """Test ceil function with a positive integer."""
    assert ceil(5.0) == 5

def test_ceil_positive_float_less_than_integer():
    """Test ceil function with a positive float less than an integer."""
    assert ceil(5.1) == 6

def test_ceil_positive_float_equal_to_integer():
    """Test ceil function with a positive float exactly equal to an integer."""
    assert ceil(5.0) == 5

def test_ceil_negative_integer():
    """Test ceil function with a negative integer."""
    assert ceil(-5.0) == -5

def test_ceil_negative_float_greater_than_integer():
    """Test ceil function with a negative float greater than an integer."""
    assert ceil(-4.9) == -4

def test_ceil_negative_float_less_than_integer():
    """Test ceil function with a negative float less than an integer."""
    assert ceil(-5.1) == -5

def test_ceil_zero():
    """Test ceil function with zero."""
    assert ceil(0.0) == 0

def test_ceil_negative_zero():
    """Test ceil function with negative zero (-0.0)."""
    # Based on doctest, ceil(-0.0) should equal math.ceil(-0.0) which is 0
    assert ceil(-0.0) == 0

def test_ceil_large_positive_number():
    """Test ceil function with a large positive number."""
    assert ceil(1000000000.0) == 1000000000

def test_ceil_large_negative_number():
    """Test ceil function with a large negative number."""
    assert ceil(-1000000000.0) == -1000000000

def test_ceil_boundary_case_just_below_integer():
    """Test boundary case just below an integer (e.g., 1.0 - epsilon)."""
    # Test case derived from doctest: ceil(1.0) == 1
    assert ceil(1.0 - 1e-9) == 1

def test_ceil_boundary_case_just_above_integer():
    """Test boundary case just above an integer (e.g., 1.0 + epsilon)."""
    # Test case derived from doctest: ceil(1.1) == 2
    assert ceil(1.0 + 1e-9) == 2