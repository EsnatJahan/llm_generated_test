import pytest
from source_module import solution
import math

def test_solution_known_values_from_doctests():
    """Tests the solution function against known values provided in the docstrings."""
    assert solution(10) == 2640
    assert solution(15) == 13160
    assert solution(20) == 41230
    assert solution(50) == 1582700

def test_solution_default_case():
    """Tests the solution function with the default value n=100."""
    # We rely on the logic being correct for n=100, although the exact value isn't provided.
    # Calculation check:
    # Sum of first 100: 100 * 101 / 2 = 5050
    # Square of sum: 5050^2 = 25502500
    # Sum of squares: n(n+1)(2n+1)/6 = 100 * 101 * 201 / 6 = 338350
    # Difference: 25502500 - 338350 = 25164150
    expected_result = 25164150
    assert solution(100) == expected_result

def test_solution_small_n_boundary():
    """Tests the solution for a very small natural number n=1."""
    # n=1:
    # Sum of squares: 1^2 = 1
    # Sum: 1
    # Square of sum: 1^2 = 1
    # Difference: 1 - 1 = 0
    assert solution(1) == 0

def test_solution_n_equals_10_verification():
    """Verifies the result for n=10 using the known value."""
    assert solution(10) == 2640

def test_solution_n_equals_15_verification():
    """Verifies the result for n=15 using the known value."""
    assert solution(15) == 13160

def test_solution_n_equals_20_verification():
    """Verifies the result for n=20 using the known value."""
    assert solution(20) == 41230

def test_solution_large_n_behavior():
    """Tests the solution with a moderately large number to ensure scaling is correct."""
    # Test n=30
    # Sum of first 30: 30 * 31 / 2 = 465
    # Square of sum: 465^2 = 216225
    # Sum of squares: 30 * 31 * 61 / 6 = 9455
    # Difference: 216225 - 9455 = 206770
    assert solution(30) == 206770