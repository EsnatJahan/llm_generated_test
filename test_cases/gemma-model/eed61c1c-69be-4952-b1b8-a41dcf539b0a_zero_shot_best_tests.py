import pytest
from source_module import solution
from math import factorial

def test_solution_known_values_from_doctests():
    """Tests solution against known values provided in the docstrings."""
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

def test_solution_small_positive_integers():
    """Tests solution for small positive integers."""
    # 4! = 24, sum = 6
    assert solution(4) == 6
    # 6! = 720, sum = 9
    assert solution(6) == 9
    # 7! = 5040, sum = 9
    assert solution(7) == 9

def test_solution_edge_case_zero():
    """Tests the edge case where num is 0."""
    # 0! = 1, sum of digits is 1
    assert solution(0) == 1

def test_solution_boundary_case_one():
    """Tests the boundary case where num is 1."""
    # 1! = 1, sum of digits is 1
    assert solution(1) == 1

def test_solution_larger_number_check():
    """Tests solution for a moderately larger number to ensure factorial calculation works."""
    # 12! = 479001600, sum = 4+7+9+0+0+1+6+0+0 = 27
    assert solution(12) == 27