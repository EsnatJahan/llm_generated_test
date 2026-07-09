import pytest
from source_module import solution


def test_solution_doctest_n_equals_3():
    """Tests the solution for n=3, expecting 0 based on doctest."""
    assert solution(3) == 0

def test_solution_doctest_n_equals_4():
    """Tests the solution for n=4, expecting 3 based on doctest."""
    assert solution(4) == 3

def test_solution_doctest_n_equals_10():
    """Tests the solution for n=10, expecting 23 based on doctest."""
    assert solution(10) == 23

def test_solution_doctest_n_equals_600():
    """Tests the solution for n=600, expecting 83700 based on doctest."""
    assert solution(600) == 83700

def test_solution_doctest_n_negative():
    """Tests the solution for a negative n, expecting 0 based on doctest."""
    assert solution(-7) == 0

def test_solution_normal_case_below_10():
    """Tests a standard case below 10, checking multiples of 3 (3, 6, 9) and 5 (5). Sum = 3+5+6+9 = 23."""
    assert solution(10) == 23

def test_solution_boundary_case_just_below_multiple():
    """Tests a boundary case where n is just above a multiple of 3 or 5."""
    # Multiples below 12: 3, 5, 6, 9, 10, 12 (12 is excluded as range is up to n-1)
    # For n=12, range is 3 to 11. Multiples: 3, 5, 6, 9, 10. Sum = 33.
    assert solution(12) == 33

def test_solution_boundary_case_multiple_of_5():
    """Tests a case where the upper limit n is a multiple of 5."""
    # Multiples below 15: 3, 5, 6, 9, 10, 12. Sum = 45.
    assert solution(15) == 45

def test_solution_large_limit():
    """Tests the solution with a larger limit to ensure correctness for larger inputs."""
    # Test a larger limit, e.g., n=100
    # Expected sum calculation for n=100:
    # Sum of multiples of 3 below 100: 3 + 6 + ... + 99 = 3 * (1 + 2 + ... + 33) = 3 * (33*34/2) = 3 * 561 = 1683
    # Sum of multiples of 5 below 100: 5 + 10 + ... + 95 = 5 * (1 + 2 + ... + 19) = 5 * (19*20/2) = 5 * 190 = 950
    # Multiples of 15 below 100: 15 + 30 + 45 + 60 + 75 + 90 = 315
    # Total sum = 1683 + 950 - 315 = 2318
    assert solution(100) == 2318