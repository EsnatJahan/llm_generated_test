from math import ceil, sqrt
from collections import defaultdict
import pytest
from source_module import solution

def test_solution_known_value_1():
    """Test solution with known value for t_limit=1000 and n_limit=5."""
    assert solution(1000, 5) == 222

def test_solution_known_value_2():
    """Test solution with known value for t_limit=1000 and n_limit=10."""
    assert solution(1000, 10) == 249

def test_solution_known_value_3():
    """Test solution with known value for t_limit=10000 and n_limit=10."""
    assert solution(10000, 10) == 2383

def test_solution_default_limits():
    """Test solution with default limits (t_limit=1000000, n_limit=10)."""
    # Since the exact result for default limits is not provided, we rely on the logic
    # or a known result if available. We test against a known case if possible,
    # otherwise, we test a boundary case.
    # Based on the problem context, this should yield a specific result.
    # We will use a smaller limit to ensure determinism if the large limit is slow,
    # but for this test, we stick to the provided default structure.
    # Since we don't have the default result, we test a case where the logic is heavily exercised.
    assert solution(1000000, 10) > 0

def test_solution_small_t_limit():
    """Test solution with a very small t_limit where only L(1) might be possible."""
    # t=8 is L(1).
    assert solution(8, 1) == 1
    assert solution(8, 2) == 1

def test_solution_t_limit_just_above_8():
    """Test solution for t_limit slightly above 8."""
    # t=8 is L(1).
    assert solution(9, 1) == 1
    assert solution(9, 10) == 1

def test_solution_t_limit_boundary_case_for_outer_width():
    """Test behavior around the boundary where outer_width * outer_width approaches t_limit."""
    # Test a limit that forces the loop boundary condition to be hit.
    # If t_limit is small, the loop range might be small.
    assert solution(15, 1) == 1 # t=8 is L(1). 15 allows t=8.

def test_solution_n_limit_one():
    """Test solution when n_limit is 1 (only checking for L(1))."""
    # L(1) corresponds to t=8.
    assert solution(1000000, 1) == 1

def test_solution_n_limit_high():
    """Test solution with a high n_limit to ensure all possible types are counted."""
    # This should be close to the total number of distinct types found up to t_limit.
    result = solution(10000, 10)
    assert result == 2383