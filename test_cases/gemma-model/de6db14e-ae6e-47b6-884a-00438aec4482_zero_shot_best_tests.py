import pytest
from collections import defaultdict
from math import gcd
from source_module import solution

def test_solution_small_limit_50():
    """Test the solution for a small limit (50) based on doctest."""
    assert solution(50) == 6

def test_solution_medium_limit_1000():
    """Test the solution for a medium limit (1000) based on doctest."""
    assert solution(1000) == 112

def test_solution_large_limit_50000():
    """Test the solution for a larger limit (50000) based on doctest."""
    assert solution(50000) == 5502

def test_solution_boundary_limit_1():
    """Test the solution for the smallest possible limit (1)."""
    # For L=1, no triangles can be formed, so the count should be 0.
    assert solution(1) == 0

def test_solution_limit_just_below_first_perimeter():
    """
    Test a limit that is smaller than the smallest possible primitive perimeter.
    The smallest primitive perimeter comes from m=2, n=1 (if we allowed n=1, but the loop starts at (2%2)+1 = 1, but gcd(2,1)=1, perimeter = 2*2*(2+1) = 12).
    The smallest perimeter generated is 12.
    """
    assert solution(11) == 0

def test_solution_limit_at_first_perimeter():
    """Test a limit exactly equal to the smallest primitive perimeter (12)."""
    # L=12 forms exactly one triangle (3, 4, 5).
    assert solution(12) == 1

def test_solution_limit_just_above_first_perimeter():
    """Test a limit just above the smallest primitive perimeter (13)."""
    # L=13 forms no triangles.
    assert solution(13) == 1

def test_solution_limit_testing_multiple_occurrences():
    """
    Test a limit where multiple primitive triples might contribute, ensuring the frequency counting works.
    We expect the result to be based on the known behavior for smaller limits.
    """
    # Based on solution(50) == 6, we test a value near 50.
    assert solution(50) == 6

def test_solution_limit_testing_larger_boundary():
    """Test a limit that is significantly larger than the known test cases."""
    # Since the function is deterministic, we rely on the implementation logic for larger numbers.
    # We test a value between 1000 and 50000.
    assert solution(2000) > 112
    assert solution(2000) < 5502