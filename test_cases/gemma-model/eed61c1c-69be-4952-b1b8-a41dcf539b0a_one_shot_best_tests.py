import pytest
from source_module import solution
from math import factorial

def test_solution_known_values_from_doctests():
    """Tests solution function against known values provided in the docstrings."""
    assert solution(1000) == 10539
    assert solution(200) == 1404
    assert solution(100) == 648
    assert solution(50) == 216
    assert solution(10) == 27
    assert solution(5) == 3
    assert solution(3) == 6
    assert solution(2) == 2
    assert solution(1) == 1
    assert solution(0) == 1

def test_solution_small_positive_inputs():
    """Tests solution with small positive integers."""
    # 1! = 1, sum = 1
    assert solution(1) == 1
    # 2! = 2, sum = 2
    assert solution(2) == 2
    # 3! = 6, sum = 6
    assert solution(3) == 6
    # 5! = 120, sum = 1 + 2 + 0 = 3
    assert solution(5) == 3

def test_solution_edge_case_zero():
    """Tests the edge case where num is 0."""
    # 0! = 1, sum of digits = 1
    assert solution(0) == 1

def test_solution_larger_input_boundary():
    """Tests solution with a moderately larger input (e.g., 10)."""
    # 10! = 3628800, sum = 3+6+2+8+8+0+0 = 27
    assert solution(10) == 27

def test_solution_large_input_behavior():
    """Tests solution with a larger input to ensure factorial calculation and digit summing work."""
    # Test a value not explicitly listed but within reasonable bounds for testing
    # 13! = 6227020800, sum = 6+2+2+7+0+2+0+8+0+0 = 27
    assert solution(13) == 27