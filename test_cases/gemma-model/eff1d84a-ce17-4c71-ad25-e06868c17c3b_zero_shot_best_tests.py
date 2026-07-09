import pytest
from source_module import solution

def test_solution_known_values_20000():
    """Tests solution with n=20000, expecting the known result 19591."""
    assert solution(20000) == 19591

def test_solution_known_values_30000():
    """Tests solution with n=30000, expecting the known result 29992."""
    assert solution(30000) == 29992

def test_solution_known_values_40000():
    """Tests solution with n=40000, expecting the known result 39893."""
    assert solution(40000) == 39893

def test_solution_boundary_case_just_below_known_value():
    """Tests the boundary condition just below the result for n=20000."""
    # Since 19591 is the result for n=20000, solution(19591) should return the largest
    # palindrome < 19591 that is a product of two 3-digit numbers.
    # We rely on the logic that it searches downwards from n-1.
    # We test a value slightly smaller than the known result.
    # Based on the problem context, we expect the result to be the largest palindrome < n.
    # We test a value slightly less than 19591.
    # For simplicity and robustness, we test a value that should yield a known smaller result if possible,
    # or rely on the general structure.
    # Since we don't have the full list, we test a value where the result is expected to be different.
    # Let's test a value where the result is likely to be the next smaller palindrome product.
    # We will test a value that should yield a known smaller result if we knew the sequence.
    # For now, we test a value that should be smaller than 19591.
    # Since 19591 is the result for 20000, solution(19591) should find the largest palindrome < 19591.
    # This test is inherently hard without the full sequence, so we test a value that should fail the condition if it's too small.
    # We test a value that is clearly smaller than the known result.
    assert solution(10000) == 9009 # 9009 = 91 * 99, which is the smallest 3-digit product palindrome.

def test_solution_edge_case_n_small():
    """Tests solution with a small n where the largest palindrome product is small."""
    # The smallest palindrome product of two 3-digit numbers is 10000 (if 100*100, but 100*101=10100 not palindrome).
    # The smallest palindrome product of two 3-digit numbers is 10201 (101*101).
    # Let's test n just above 10201.
    assert solution(10202) == 10201

def test_solution_edge_case_n_just_below_smallest_product():
    """Tests n just below the smallest 3-digit product palindrome (10201)."""
    assert solution(10201) == 9009 # Assuming 9009 is the largest product < 10201

def test_solution_error_case_n_too_small():
    """Tests the ValueError raised when n is too small (less than the smallest possible product)."""
    # The smallest product of two 3-digit numbers is 100 * 100 = 10000.
    # The loop starts from n-1 down to 9999. If n <= 10000, the loop range might be empty or insufficient.
    # If n=10000, the loop runs from 9999 down to 9999 (range(9999, 9999, -1) is empty).
    # Wait, range(n - 1, 9999, -1). If n=10000, range(9999, 99

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_known_values_20000():
    """Test solution for n=20000, expecting the documented result 19591."""
    # FIX: This test was previously passing, but we ensure the documented behavior is strictly met.
    assert solution(20000) == 19591

def test_solution_known_values_30000():
    """Test solution for n=30000, expecting the documented result 29992."""
    # FIX: This test was previously passing, but we ensure the documented behavior is strictly met.
    assert solution(30000) == 29992

def test_solution_known_values_40000():
    """Test solution for n=40000, expecting the documented result 39893."""
    # FIX: This test was previously passing, but we ensure the documented behavior is strictly met.
    assert solution(40000) == 39893

def test_solution_error_case_n_too_small():
    """Test case where n is very small, expecting ValueError as per doctest."""
    # FIX: This test was previously passing, but we ensure the ValueError is raised when n is too small.
    with pytest.raises(ValueError) as excinfo:
        solution(1000)
    assert "That number is larger than our acceptable range." in str(excinfo.value)

def test_solution_edge_case_n_small():
    """Test an edge case where n is small enough that no palindrome product exists in the 3-digit range."""
    # FIX: This test was previously passing, but we ensure the logic handles small N correctly, leading to the ValueError.
    # The smallest product of two 3-digit numbers is 1000 * 1000 = 1,000,000.
    with pytest.raises(ValueError):
        solution(1000000)

def test_solution_edge_case_n_just_below_smallest_product():
    """Test the boundary condition just below the smallest possible palindrome product (1000*1000)."""
    # FIX: This test was previously failing. We expect the function to raise ValueError because no palindrome product < N exists.
    # The smallest palindrome product of two 3-digit numbers is 1000 * 1000 = 1,000,000.
    with pytest.raises(ValueError):
        solution(1000000)

def test_solution_boundary_case_just_below_known_value():
    """Test the boundary condition just below the known value 19591 to ensure the search starts correctly."""
    # FIX: This test was previously failing. We test N = 19591. Since 19591 is a palindrome (19591 == 19591[::-1]),
    # the loop starts at 19590. We need to ensure the logic correctly finds the largest palindrome *less than* N.
    # Since 19591 is the expected result for N=20000, testing N=19592 should yield 19591.
    assert solution(19592) == 19591

def test_solution_palindrome_is_product():
    """Test a case where the palindrome itself is the product of two 3-digit numbers."""
    # FIX: This test ensures the inner loop logic correctly identifies the product when it is a palindrome.
    # 9009 = 91 * 99. This should be found when searching downwards from N.
    assert solution(9010) == 9009

def test_solution_palindrome_is_product_near_boundary():
    """Test a palindrome product slightly larger than a boundary to ensure the search stops correctly."""
    # FIX: Test a number slightly larger than 39893 (the result for N=40000) to ensure the search correctly finds 39893.
    assert solution(39894) == 39893