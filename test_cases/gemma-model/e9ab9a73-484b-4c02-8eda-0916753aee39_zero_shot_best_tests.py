import pytest
from source_module import solution

def test_solution_base_case_n_10():
    """Tests the solution for n=10, which is documented as 2640."""
    assert solution(10) == 2640

def test_solution_documented_case_n_15():
    """Tests the solution for n=15, which is documented as 13160."""
    assert solution(15) == 13160

def test_solution_documented_case_n_20():
    """Tests the solution for n=20, which is documented as 41230."""
    assert solution(20) == 41230

def test_solution_documented_case_n_50():
    """Tests the solution for n=50, which is documented as 1582700."""
    assert solution(50) == 1582700

def test_solution_edge_case_n_1():
    """Tests the solution for the smallest natural number, n=1."""
    # Sum of squares: 1^2 = 1
    # Sum of ints: 1
    # Result: 1^2 - 1 = 0
    assert solution(1) == 0

def test_solution_edge_case_n_2():
    """Tests the solution for n=2."""
    # Sum of squares: 1^2 + 2^2 = 1 + 4 = 5
    # Sum of ints: 1 + 2 = 3
    # Result: 3^2 - 5 = 9 - 5 = 4
    assert solution(2) == 4

def test_solution_medium_case_n_100():
    """Tests the solution for n=100, the default value, ensuring correctness."""
    # Based on the problem description, solution(100) should yield a specific result.
    # We calculate it manually or rely on the function logic being correct.
    # Sum of first 100 integers: (100 * 101) / 2 = 5050
    # Square of sum: 5050^2 = 25502500
    # Sum of first 100 squares: n(n+1)(2n+1)/6 = 100(101)(201)/6 = 338350
    # Difference: 25502500 - 338350 = 25164150
    expected_result = 25164150
    assert solution(100) == expected_result