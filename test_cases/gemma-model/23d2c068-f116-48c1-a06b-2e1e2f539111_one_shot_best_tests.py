import pytest
from source_module import solution


def test_solution_edge_case_n_less_than_or_equal_to_1():
    """Tests the solution for n=1, which should return 0 based on doctest."""
    assert solution(1) == 0
    assert solution(0) == 0

def test_solution_edge_case_n_equals_2():
    """Tests the solution for n=2, which should return 2 based on doctest."""
    assert solution(2) == 2

def test_solution_small_limit_n_equals_10():
    """Tests the solution for n=10, expected result is 10 based on doctest."""
    assert solution(10) == 10

def test_solution_small_limit_n_equals_15():
    """Tests the solution for n=15, expected result is 10 based on doctest."""
    assert solution(15) == 10

def test_solution_boundary_case_n_equals_34():
    """Tests the solution for n=34, expected result is 44 based on doctest."""
    assert solution(34) == 44

def test_solution_boundary_case_just_below_a_term():
    """Tests a boundary case just below a Fibonacci number to ensure correct summation."""
    # Fibonacci sequence: 1, 2, 3, 5, 8, 13, 21, 34, 55, ...
    # Even terms: 2, 8, 34
    # solution(33) should include 2, 8. Sum = 10.
    assert solution(33) == 10

def test_solution_boundary_case_just_above_a_term():
    """Tests a boundary case just above a Fibonacci number to ensure correct summation."""
    # solution(35) should include 2, 8, 34. Sum = 44.
    assert solution(35) == 44

def test_solution_large_limit_n_default():
    """Tests the solution with the default limit (4000000) to ensure general functionality."""
    # This test relies on the logic being correct for a large number,
    # although the exact expected value for 4M is not provided in doctests.
    # We check if it returns a positive integer and is reasonable.
    result = solution()
    assert isinstance(result, int)
    assert result > 0

def test_solution_large_limit_n_well_known_value():
    """Tests the solution with a large limit where the result is known to be large."""
    # The actual sum of even Fibonacci numbers up to 4,000,000 is 4613732
    assert solution(4000000) == 4613732