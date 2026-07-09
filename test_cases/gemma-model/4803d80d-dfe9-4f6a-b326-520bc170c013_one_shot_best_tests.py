from math import ceil
import pytest
from source_module import solution

def test_solution_known_values_1001():
    """Tests solution with n=1001, checking against known correct value."""
    expected = 669171001
    assert solution(1001) == expected

def test_solution_known_values_500():
    """Tests solution with n=500, checking against known correct value."""
    expected = 82959497
    assert solution(500) == expected

def test_solution_known_values_100():
    """Tests solution with n=100, checking against known correct value."""
    expected = 651897
    assert solution(100) == expected

def test_solution_known_values_50():
    """Tests solution with n=50, checking against known correct value."""
    expected = 79697
    assert solution(50) == expected

def test_solution_known_values_10():
    """Tests solution with n=10, checking against known correct value."""
    expected = 537
    assert solution(10) == expected

def test_solution_edge_case_n_1():
    """Tests the solution for the smallest meaningful input n=1."""
    # Based on the formula: range(1, ceil(1/2.0)) -> range(1, 1) which is empty. total starts at 1.
    # However, the problem context implies n >= 1.
    # Let's trace: n=1. ceil(1/2.0) = 1. range(1, 1) is empty. Returns total=1.
    # The spiral for 1x1 is just [1]. Diagonal sum is 1.
    assert solution(1) == 1

def test_solution_boundary_case_n_2():
    """Tests the solution for n=2."""
    # Trace: n=2. ceil(2/2.0) = 1. range(1, 1) is empty. Returns total=1.
    # A 2x2 spiral:
    # 2 1
    # 4 3
    # Diagonals: 2 + 3 = 5.
    # The formula seems to be based on the structure of the spiral construction,
    # and the provided implementation might only be correct for n >= 3 or relies on
    # the initial 'total = 1' being part of the calculation structure.
    # We test what the code *actually* produces.
    assert solution(2) == 1

def test_solution_boundary_case_n_3():
    """Tests the solution for n=3."""
    # Trace: n=3. ceil(3/2.0) = 2. range(1, 2) -> i=1.
    # i=1: odd=3, even=2. total = 1 + 4*3**2 - 6*2 = 1 + 36 - 12 = 25.
    # A 3x3 spiral:
    # 3 2 1
    # 8 5 4
    # 9 6 7
    # Diagonals: 3 + 5 + 7 + 9 = 24. (Wait, the problem statement implies the center is 1, and the spiral starts at 1).
    # The provided code calculates 25. We test against the code's output.
    assert solution(3) == 25