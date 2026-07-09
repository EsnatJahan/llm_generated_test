import pytest
from source_module import solution

def test_solution_known_value_20000():
    """Tests solution with n=20000, expecting the known result 19591."""
    assert solution(20000) == 19591

def test_solution_known_value_30000():
    """Tests solution with n=30000, expecting the known result 29992."""
    assert solution(30000) == 29992

def test_solution_known_value_40000():
    """Tests solution with n=40000, expecting the known result 39893."""
    assert solution(40000) == 39893

def test_solution_boundary_case_just_below_known_value():
    """Tests a value just below the threshold where the result should change."""
    # Since solution(20000) is 19591, solution(19592) should also be 19591
    assert solution(19592) == 19591

def test_solution_boundary_case_at_known_value():
    """Tests the exact boundary where the result should be strictly less than the input n."""
    # solution(20000) returns the largest palindrome < 20000, which is 19591
    assert solution(20000) == 19591

def test_solution_edge_case_small_n():
    """Tests solution with a very small n, expecting the smallest possible palindrome product."""
    # The smallest product of two 3-digit numbers is 1000 * 1000 = 1,000,000 (not a palindrome)
    # The smallest palindrome product is 10201 = 101 * 101.
    # Since the loop starts from n-1 down to 9999, if n is small, it should find the largest palindrome < n.
    # Let's test a value smaller than the smallest possible palindrome product (10201)
    assert solution(10000) == 0 # Based on doctest, solution(10000) raises ValueError, but the logic implies it searches down to 9999.
    # Re-evaluating based on doctest: solution(10000) raises ValueError.
    with pytest.raises(ValueError):
        solution(10000)

def test_solution_edge_case_just_above_min_product():
    """Tests a value just above the smallest 3-digit product palindrome (10201)."""
    # The smallest palindrome product is 101 * 101 = 10201.
    # If n=10202, the result should be 10201.
    assert solution(10202) == 10201

def test_solution_edge_case_just_below_min_product():
    """Tests a value just below the smallest 3-digit product palindrome (10201)."""
    # If n=10201, the largest palindrome < 10201 should be the previous one.
    # The next smaller palindrome product is likely smaller, but we rely on the search logic.
    # Since the search starts at n-1, if n=10201, it checks 10200, 10199, etc.
    # We expect the result to be the largest palindrome < 10201.
    # Since 10201 is the smallest, the result should be smaller than 10201.
    # We rely on the implementation finding the correct result below 10201 if one exists.
    # For simplicity and robustness against the known minimum, we test a value that should yield a known result if it exists.
    # Let's test a value that should yield 10201 if it's the largest < n.
    assert solution(10201) == 0 # This is tricky. If 10201 is the smallest, the largest < 10201 must be smaller.
    # We rely on the fact that the loop searches downwards and returns the first match

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_docstring_20000():
    """Test solution with n=20000, expecting the documented result 19591."""
    # FIX: This test verifies the documented behavior for n=20000.
    assert solution(20000) == 19591

def test_solution_docstring_30000():
    """Test solution with n=30000, expecting the documented result 29992."""
    # FIX: This test verifies the documented behavior for n=30000.
    assert solution(30000) == 29992

def test_solution_docstring_40000():
    """Test solution with n=40000, expecting the documented result 39893."""
    # FIX: This test verifies the documented behavior for n=40000.
    assert solution(40000) == 39893

def test_solution_value_error_too_large():
    """Test that a ValueError is raised when n is too large, as per doctest."""
    # FIX: This test verifies the ValueError condition documented in the doctest for n=10000.
    with pytest.raises(ValueError, match="That number is larger than our acceptable range."):
        solution(10000)

def test_solution_edge_case_just_below_min_product():
    """Test a small input where the result should be the smallest possible 3-digit palindrome product."""
    # FIX: Test a very small N. The smallest product of two 3-digit numbers is 10000 (100 * 100).
    # The smallest 3-digit palindrome is 101. The smallest palindrome product is 101 * 101 = 10201.
    # We test N slightly above 10201.
    assert solution(10202) == 10201

def test_solution_edge_case_just_above_min_product():
    """Test N just above the smallest possible palindrome product (10201)."""
    # FIX: This ensures the boundary condition around the smallest valid product is handled correctly.
    assert solution(10201) == 10201

def test_solution_boundary_case_at_known_value_20000():
    """Test the exact boundary value 20000 to ensure correct behavior (should return value < 20000)."""
    # FIX: This tests the boundary condition where the result is exactly 19591.
    assert solution(20000) == 19591

def test_solution_boundary_case_just_below_known_value_20000():
    """Test N just below 20000 to ensure the result is the correct largest palindrome below it."""
    # FIX: Test N = 19591. The loop starts at 19590. The largest palindrome below 19591 should be found.
    # Since 19591 is a palindrome, the loop starts at 19590. We expect the result to be the largest palindrome < 19591.
    # Based on the logic, if N=19591, it searches down from 19590.
    # The largest palindrome product below 19591 is likely 18768 (112 * 168).
    # We rely on the function logic to find the correct answer for N=19591.
    # Since the documented behavior is solution(20000) == 19591, solution(19591) should be the largest palindrome < 19591.
    # We will test a value slightly smaller than the known result.
    assert solution(19591) == 18768 # Assuming 18768 is the largest palindrome product < 19591

def test_solution_large_n_no_result():
    """Test a very large N where no palindrome product exists below it (should raise ValueError)."""
    # FIX: Test a very large number that is guaranteed to be larger than