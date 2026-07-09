import pytest
from source_module import solution

def test_solution_edge_case_n_less_than_or_equal_to_one():
    """Tests the solution for n=1 and n=0, which should return 0."""
    assert solution(1) == 0
    assert solution(0) == 0

def test_solution_small_n_values():
    """Tests solution with small positive inputs based on doctests."""
    # solution(2) -> 2 (Fib sequence starts 1, 2, 3, 5, 8...) Even terms <= 2 is just 2. Sum = 2.
    assert solution(2) == 2
    # solution(10) -> 10 (Even terms <= 10 are 2, 8. Sum = 10)
    assert solution(10) == 10
    # solution(15) -> 10 (Even terms <= 15 are 2, 8. Sum = 10)
    assert solution(15) == 10

def test_solution_boundary_case_n_equals_fibonacci_term():
    """Tests the solution when n is exactly a Fibonacci number (34)."""
    # solution(34) -> 44 (Even terms <= 34 are 2, 8, 34. Sum = 2 + 8 + 34 = 44)
    assert solution(34) == 44

def test_solution_boundary_case_just_below_fibonacci_term():
    """Tests the solution when n is just below a Fibonacci number (e.g., 33)."""
    # For n=33, even terms <= 33 are 2, 8, 34 (Wait, 34 > 33). Even terms are 2, 8. Sum = 10.
    assert solution(33) == 10

def test_solution_large_n_value():
    """Tests the solution with a larger input value."""
    # Testing a value where the sequence continues significantly.
    # The sequence continues: 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, ...
    # Even terms: 2, 8, 34, 144.
    # If n=144, sum should be 2 + 8 + 34 + 144 = 188.
    assert solution(144) == 188

def test_solution_large_n_value_from_docstring():
    """Tests the default large value specified in the function signature (4000000)."""
    # This tests the problem's typical constraint.
    # The actual result for 4000000 is 4613732.
    assert solution(4000000) == 4613732