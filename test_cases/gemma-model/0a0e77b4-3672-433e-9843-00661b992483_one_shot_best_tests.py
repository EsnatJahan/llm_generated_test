from __future__ import annotations
import pytest
from source_module import solution
from math import isclose

def test_solution_known_values_20():
    """Tests the solution for target=20, expecting the known result 6."""
    assert solution(20) == 6

def test_solution_known_values_2000():
    """Tests the solution for target=2000, expecting the known result 72."""
    assert solution(2000) == 72

def test_solution_known_values_large_target():
    """Tests the solution for a large target (2 billion), expecting the known result 86595."""
    assert solution(2000000000) == 86595

def test_solution_target_near_boundary():
    """Tests a target value slightly above the known boundary to ensure logic holds."""
    # Based on the logic, we expect the result to change when the target moves significantly.
    # We test a value slightly larger than 2000, expecting a different result than 72.
    # Since we don't have an explicit known value, we rely on the implementation logic being sound
    # and check that the output is an integer.
    result = solution(2001)
    assert isinstance(result, int)
    # We cannot assert a specific value without knowing the exact calculation for 2001,
    # but we ensure it runs and returns an integer.

def test_solution_target_small_value():
    """Tests a very small target value (e.g., 1), expecting a small result."""
    # T(1)=1, T(2)=3. Product 3. Target 1.
    # T(1)=1, T(1)=1. Product 1. Closest to 1. Area = 1*1 = 1.
    assert solution(1) == 1

def test_solution_target_zero():
    """Tests the solution for target=0, expecting 0."""
    # If target is 0, the closest product is 0*0 = 0. Area should be 0.
    assert solution(0) == 0

def test_solution_target_large_value_check_type():
    """Tests a very large target to ensure the return type is int."""
    result = solution(10**12)
    assert isinstance(result, int)
    assert result > 0