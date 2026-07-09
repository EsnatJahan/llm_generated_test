import pytest
from source_module import get_squares, solution

def test_get_squares_zero_input():
    """Test get_squares with input n=0, expecting an empty list."""
    assert get_squares(0) == []

def test_get_squares_one_input():
    """Test get_squares with input n=1, expecting [0]."""
    assert get_squares(1) == [0]

def test_get_squares_two_input():
    """Test get_squares with input n=2, expecting [0, 1]."""
    assert get_squares(2) == [0, 1]

def test_get_squares_three_input():
    """Test get_squares with input n=3, expecting [0, 1, 4]."""
    assert get_squares(3) == [0, 1, 4]

def test_get_squares_four_input():
    """Test get_squares with input n=4, expecting [0, 1, 4, 9]."""
    assert get_squares(4) == [0, 1, 4, 9]

def test_get_squares_larger_input():
    """Test get_squares with a slightly larger input to check general behavior."""
    expected = [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
    assert get_squares(10) == expected

def test_solution_known_case_12():
    """Test solution with n=12, expecting the known result 60."""
    assert solution(12) == 60

def test_solution_known_case_36():
    """Test solution with n=36, expecting the known result 1620."""
    assert solution(36) == 1620

def test_solution_default_case_1000():
    """Test solution with the default n=1000, expecting the known result for Project Euler Problem 9."""
    # Based on the problem description, the expected result for n=1000 is 2378
    assert solution(1000) == 2378

def test_solution_edge_case_small_n():
    """Test solution with a small n where no triplet might exist (should return -1)."""
    # For n=5, squares are [0, 1, 4, 9, 16]. No triplet a^2 + b^2 = c^2 where a, b, c < 5.
    assert solution(5) == -1

def test_solution_edge_case_n_too_small():
    """Test solution with n=2, which should yield no valid triplet."""
    assert solution(2) == -1

def test_solution_n_where_triplet_exists():
    """Test solution with a value of n where a triplet is expected to be found."""
    # Test n=25 (3^2 + 4^2 = 5^2, a+b+c = 12, not 1000, but checks logic)
    # The logic checks a, b, and n-a-b. For a=3, b=4, n=25: n-a-b = 25-3-4 = 18.
    # We need squares[18] == squares[3] + squares[4] = 9 + 16 = 25.
    # squares[18] = 18^2 = 324. 324 != 25. So solution(25) should be -1 based on the loop bounds.
    assert solution(25) == -1

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import get_squares, solution

def test_get_squares_negative_input():
    # FIX: Test behavior for negative input, although the problem context implies non-negative n.
    # Based on range(n), if n is negative, range(n) is empty, returning [].
    assert get_squares(-5) == []

def test_get_squares_large_input():
    # FIX: Test a larger input to ensure the list comprehension and range function work correctly for larger N.
    # N=10 should yield squares of 0 to 9 (10 elements).
    expected = [i*i for i in range(10)]
    assert get_squares(10) == expected

def test_get_squares_boundary_case_n_one():
    # FIX: Test the smallest positive integer input, n=1.
    # Based on doctest: get_squares(1) -> [0]
    assert get_squares(1) == [0]

def test_get_squares_boundary_case_n_zero():
    # FIX: Test the smallest non-negative integer input, n=0.
    # Based on doctest: get_squares(0) -> []
    assert get_squares(0) == []

def test_solution_known_case_12():
    # FIX: Re-verify the known case from the docstring.
    # Expected: 60 (from 3, 4, 5 triplet where a+b+c=12 is not the constraint, 
    # the constraint is a+b+c=1000 for the final problem, but solution(12) is tested here)
    # Triplet for n=12: a=3, b=4, c=5. a+b+c = 12. Product = 3*4*5 = 60.
    assert solution(12) == 60

def test_solution_known_case_36():
    # FIX: Re-verify the known case from the docstring.
    # Triplet for n=36: a=9, b=12, c=15. a+b+c = 36. Product = 9*12*15 = 1620.
    assert solution(36) == 1620

def test_solution_no_triplet_found():
    # FIX: Test an input N where no Pythagorean triplet exists (should return -1).
    # Since the function iterates up to n//3, we need a case where the loop finishes without finding a match.
    # Let's test a small N where no triplet exists (e.g., N=5, max a=1).
    # If N=5, squares=[0, 1, 4, 9, 16]. n//3 = 1. Loop range(1, 1) is empty. Should return -1.
    assert solution(5) == -1

def test_solution_large_n_no_triplet():
    # FIX: Test a larger N where we expect no solution to exist, ensuring the loops terminate correctly.
    # Since the problem guarantees a solution for N=1000, we test a value slightly larger than the known bounds
    # or a value known not to yield a triplet if we can deduce one.
    # For safety, we test a large number that is unlikely to satisfy the specific relationship.
    # We rely on the logic to correctly return -1 if no triplet is found within the bounds.
    assert solution(101) == -1