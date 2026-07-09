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

def test_solution_boundary_case_just_below_multiple():
    """Tests a boundary case where n is just above a multiple of 3 or 5."""
    # Multiples below 10: 3, 5, 6, 9. Sum = 23.
    assert solution(10) == 23

def test_solution_boundary_case_n_equals_5():
    """Tests when n is exactly 5. Multiples below 5: 3. Sum = 3."""
    # Multiples of 3: [3]. Multiples of 5: []. Set is {3}. Sum is 3.
    assert solution(5) == 3