import pytest
from source_module import solution
import math

def test_solution_base_case_n_10():
    """Test the solution for n=10, which is documented as 2640."""
    assert solution(10) == 2640

def test_solution_documented_case_n_15():
    """Test the solution for n=15, which is documented as 13160."""
    assert solution(15) == 13160

def test_solution_documented_case_n_20():
    """Test the solution for n=20, which is documented as 41230."""
    assert solution(20) == 41230

def test_solution_documented_case_n_50():
    """Test the solution for n=50, which is documented as 1582700."""
    assert solution(50) == 1582700

def test_solution_edge_case_n_1():
    """Test the solution for the smallest natural number, n=1."""
    # Sum of squares: 1^2 = 1
    # Sum: 1
    # Square of sum: 1^2 = 1
    # Difference: 1 - 1 = 0
    assert solution(1) == 0

def test_solution_edge_case_n_2():
    """Test the solution for n=2."""
    # Sum of squares: 1^2 + 2^2 = 1 + 4 = 5
    # Sum: 1 + 2 = 3
    # Square of sum: 3^2 = 9
    # Difference: 9 - 5 = 4
    assert solution(2) == 4

def test_solution_small_n_n_3():
    """Test the solution for n=3."""
    # Sum of squares: 1^2 + 2^2 + 3^2 = 1 + 4 + 9 = 14
    # Sum: 1 + 2 + 3 = 6
    # Square of sum: 6^2 = 36
    # Difference: 36 - 14 = 22
    assert solution(3) == 22

def test_solution_larger_n_n_100():
    """Test the solution for the default value n=100."""
    # This tests the main problem statement case.
    # Sum of first 100: S = 100 * 101 / 2 = 5050
    # Square of sum: 5050^2 = 25502500
    # Sum of squares: S2 = n(n+1)(2n+1)/6 = 100(101)(201)/6 = 338350
    # Difference: 25502500 - 338350 = 25164150
    expected_result = 25164150
    assert solution(100) == expected_result