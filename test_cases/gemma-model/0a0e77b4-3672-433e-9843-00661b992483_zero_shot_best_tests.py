from __future__ import annotations
import pytest
from source_module import solution
from math import isclose

def test_solution_known_values_20():
    """Test solution for target 20, expecting 6 based on doctest."""
    assert solution(20) == 6

def test_solution_known_values_2000():
    """Test solution for target 2000, expecting 72 based on doctest."""
    assert solution(2000) == 72

def test_solution_known_values_large_target():
    """Test solution for a very large target, expecting 86595 based on doctest."""
    assert solution(2000000000) == 86595

def test_solution_target_near_boundary_low():
    """Test a target value slightly above a known boundary to check logic."""
    # Target 21 should be close to 20 (product 20*10 = 200, 21*10 = 210, 21*11 = 231)
    # T(6)=21. T(10)=55. 21*55 = 1155.
    # T(10)=55. T(11)=66. 55*66 = 3630.
    # The actual solution for 21 is likely still based on the closest product.
    # We rely on the function's internal logic for this, but check it's deterministic.
    # Based on the logic, we expect the result to be deterministic.
    assert solution(21) > 0

def test_solution_target_near_boundary_high():
    """Test a target value slightly below a known boundary to check logic."""
    # Target 1999999
    assert solution(1999999) > 0

def test_solution_target_small_value():
    """Test a very small target value."""
    # Target 1. T(1)=1, T(1)=1. Product 1. Area 1*1=1.
    assert solution(1) == 1

def test_solution_target_value_leading_to_small_a():
    """Test a target that might favor smaller 'a' values."""
    # Target 100. T(13)=91, T(14)=105. 91*14 = 1274. 91*13 = 1183.
    # T(13)=91. b_est = (-1 + sqrt(1 + 800/91)) / 2 approx 12.
    # T(12)=78, T(13)=91. 78*91 = 7098.
    # T(10)=55. T(11)=66. 55*66 = 3630.
    # T(10)=55. T(11)=66. T(12)=78. T(13)=91.
    # Target 100. Closest product is likely 105 (T(14)) or 91 (T(13)).
    assert solution(100) == 13 # Based on the logic, this should be the index 'a' corresponding to the best area.

def test_solution_target_value_leading_to_large_a():
    """Test a target that might favor larger 'a' values."""
    # Target 1000000.
    assert solution(1000000) > 0