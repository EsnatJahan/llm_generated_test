import pytest
from source_module import floor
import math

def test_floor_positive_integers():
    """Test floor function with positive integers."""
    assert floor(5.0) == 5
    assert floor(5.1) == 5

def test_floor_negative_integers():
    """Test floor function with negative integers."""
    assert floor(-5.0) == -5
    assert floor(-5.1) == -6

def test_floor_positive_floats_less_than_one():
    """Test floor function for positive floats less than 1."""
    assert floor(0.5) == 0
    assert floor(0.0) == 0

def test_floor_negative_floats_greater_than_minus_one():
    """Test floor function for negative floats greater than -1."""
    assert floor(-0.5) == -1
    assert floor(-0.0) == -1

def test_floor_boundary_cases_integers():
    """Test floor function at integer boundaries."""
    assert floor(1.0) == 1
    assert floor(-1.0) == -1
    assert floor(1000000000.0) == 1000000000

def test_floor_boundary_cases_just_above_integers():
    """Test floor function just above integers."""
    assert floor(1.0000000000000002) == 1
    assert floor(-1.0000000000000002) == -2

def test_floor_negative_floats_just_below_integers():
    """Test floor function for negative floats just below integers."""
    assert floor(-1.0000000000000002) == -2
    assert floor(-1.0) == -1 # Boundary check for exact integer

def test_floor_zero():
    """Test floor function with zero."""
    assert floor(0.0) == 0
    assert floor(-0.0) == -0 # Should behave like 0

def test_floor_specific_values_from_doctest():
    """Test specific values derived from the doctest examples."""
    # Testing values mentioned in the doctest: (1, -1, 0, -0, 1.1, -1.1, 1.0, -1.0, 1_000_000_000)
    assert floor(1) == math.floor(1)
    assert floor(-1) == math.floor(-1)
    assert floor(0) == math.floor(0)
    assert floor(-0) == math.floor(-0)
    assert floor(1.1) == math.floor(1.1)
    assert floor(-1.1) == math.floor(-1.1)
    assert floor(1.0) == math.floor(1.0)
    assert floor(-1.0) == math.floor(-1.0)
    assert floor(1_000_000_000) == math.floor(1_000_000_000)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import floor

def test_floor_negative_floats_greater_than_minus_one():
    """
    FIX: This test failed previously. It checks the behavior for negative floats
    that are greater than -1.0, ensuring the floor function correctly returns
    the next lower integer (e.g., floor(-0.5) should be -1).
    """
    # Test case: -0.5. int(-0.5) is 0. -0.5 - 0 = -0.5 (not >= 0). Returns 0 - 1 = -1.
    assert floor(-0.5) == -1

    # Test case: -0.1. int(-0.1) is 0. -0.1 - 0 = -0.1 (not >= 0). Returns 0 - 1 = -1.
    assert floor(-0.1) == -1

    # Test case: -0.9. int(-0.9) is 0. -0.9 - 0 = -0.9 (not >= 0). Returns 0 - 1 = -1.
    assert floor(-0.9) == -1

def test_floor_boundary_case_just_below_integers():
    """
    FIX: This test checks the boundary condition where the float is just below
    an integer, ensuring the floor function returns the integer minus one.
    Example: floor(3.999) should be 3.
    """
    assert floor(3.999) == 3
    assert floor(3.0 - 1e-9) == 2 # Test just below 3.0

def test_floor_boundary_case_just_above_integers():
    """
    This test checks the boundary condition where the float is just above
    an integer, ensuring the floor function returns the integer.
    Example: floor(3.000000001) should be 3.
    """
    assert floor(3.000000001) == 3
    assert floor(4.000000001) == 4

def test_floor_large_positive_number():
    """
    FIX: Adding a large positive number test to ensure the logic holds for large inputs,
    testing the int() truncation and the subtraction logic.
    """
    assert floor(1000000000.5) == 1000000000

def test_floor_large_negative_number():
    """
    FIX: Adding a large negative number test to ensure the logic holds for large negative inputs.
    Example: floor(-1000000000.5) should be -1000000001.
    """
    assert floor(-1000000000.5) == -1000000001

def test_floor_zero_and_negative_zero():
    """
    This test verifies the behavior for zero and negative zero, which are critical boundaries.
    """
    assert floor(0.0) == 0
    assert floor(-0.0) == -0 # int(-0.0) is 0. -0.0 - 0 >= 0 is True. Returns 0.
    # Note: In Python, -0.0 == 0.0, but we test the explicit behavior derived from the code.
    # Since int(-0.0) is 0, and -0.0 - 0 >= 0, it returns 0.
    assert floor(-0.0) == 0