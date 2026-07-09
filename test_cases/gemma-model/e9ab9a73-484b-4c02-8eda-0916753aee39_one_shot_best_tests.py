import pytest
from source_module import solution

def test_solution_known_values_from_doctests():
    """Tests the solution function against known values provided in the docstrings."""
    assert solution(10) == 2640
    assert solution(15) == 13160
    assert solution(20) == 41230
    assert solution(50) == 1582700

def test_solution_boundary_case_n_equals_1():
    """Tests the solution for the smallest natural number n=1."""
    # Sum of squares (1^2) = 1
    # Sum of ints (1) = 1, Square of sum = 1^2 = 1
    # Difference = 1 - 1 = 0
    assert solution(1) == 0

def test_solution_small_n_case():
    """Tests the solution for a small, non-documented value (n=3)."""
    # n=3:
    # Sum of squares: 1^2 + 2^2 + 3^2 = 1 + 4 + 9 = 14
    # Sum of ints: 1 + 2 + 3 = 6, Square of sum = 6^2 = 36
    # Difference: 36 - 14 = 22
    assert solution(3) == 22

def test_solution_larger_n_case():
    """Tests the solution for a moderately larger value (n=100, as per problem description)."""
    # We rely on the implementation logic for this, as the exact value isn't provided.
    # The calculation is: (n(n+1)/2)^2 - (n(n+1)(2n+1)/6)
    # For n=100:
    # Sum of ints = 100 * 101 / 2 = 5050
    # Sum of ints squared = 5050^2 = 25502500
    # Sum of squares = 100 * 101 * 201 / 6 = 338350
    # Expected difference: 25502500 - 338350 = 25164150
    assert solution(100) == 25164150