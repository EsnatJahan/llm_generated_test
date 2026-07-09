from math import gcd
from collections import defaultdict
import pytest
from source_module import solution

def test_solution_doc_test_small_limit():
    """Test solution with a small limit based on doctest."""
    assert solution(50) == 6

def test_solution_doc_test_medium_limit():
    """Test solution with a medium limit based on doctest."""
    assert solution(1000) == 112

def test_solution_doc_test_large_limit():
    """Test solution with a larger limit based on doctest."""
    assert solution(50000) == 5502

def test_solution_limit_boundary_condition_zero():
    """Test solution with limit of 0, expecting 0."""
    assert solution(0) == 0

def test_solution_limit_boundary_condition_one():
    """Test solution with limit of 1, expecting 0 (no triangles possible)."""
    assert solution(1) == 0

def test_solution_limit_just_below_first_primitive():
    """
    Test a limit just below the smallest possible primitive perimeter.
    The smallest primitive perimeter comes from m=2, n=1 (but gcd(2,1)=1, but n must be odd, so n=1 is skipped).
    The smallest valid pair is m=2, n=3 (gcd(2,3)=1). Perimeter = 2*2*(2+3) = 20.
    If limit < 20, the result should be 0.
    """
    assert solution(19) == 0

def test_solution_limit_just_above_first_primitive():
    """
    Test a limit just above the smallest possible primitive perimeter (20).
    The perimeter 20 corresponds to the (3, 4, 5) triangle scaled by 4 (or primitive (3,4,5) scaled by 4).
    The perimeter 20 is generated when euclid_m=2, euclid_n=3.
    """
    # Based on the logic, L=20 should have frequency 1 initially.
    # The loop starts checking perimeters from primitive_perimeter.
    assert solution(20) == 1

def test_solution_limit_testing_multiple_occurrences():
    """
    Test a limit where multiple perimeters might occur, ensuring only those with frequency 1 are counted.
    We rely on the known value for 50 to confirm the logic handles frequency counting correctly.
    """
    assert solution(50) == 6

# --- New tests from Iteration 2 ---
from math import gcd
from collections import defaultdict
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_doc_test_small_limit():
    """Test solution with a small limit, verifying against doctest."""
    # FIX: This test verifies the documented behavior for a small input.
    assert solution(50) == 6

def test_solution_doc_test_medium_limit():
    """Test solution with a medium limit, verifying against doctest."""
    # FIX: This test verifies the documented behavior for a medium input.
    assert solution(1000) == 112

def test_solution_doc_test_large_limit():
    """Test solution with a large limit, verifying against doctest."""
    # FIX: This test verifies the documented behavior for a large input.
    assert solution(50000) == 5502

def test_solution_limit_boundary_condition_zero():
    """Test the boundary condition where the limit is 0."""
    # FIX: Test the absolute minimum limit (0). The loop condition 2 * euclid_m * (euclid_m + 1) <= 0 will fail immediately.
    assert solution(0) == 0

def test_solution_limit_boundary_condition_one():
    """Test the boundary condition where the limit is 1."""
    # FIX: Test the limit 1. No primitive perimeter (smallest is 2*2*(2+1)=12) will be generated.
    assert solution(1) == 0

def test_solution_limit_just_below_first_primitive():
    """Test a limit just below the smallest possible perimeter (12)."""
    # FIX: This test targets the failure point mentioned in the previous run.
    # Since the smallest perimeter is 12, any limit < 12 should yield 0.
    assert solution(11) == 0

def test_solution_limit_just_above_first_primitive():
    """Test a limit just above the smallest possible perimeter (12)."""
    # FIX: Test the smallest valid case where one triangle (perimeter 12) should be counted.
    # Perimeter 12 comes from (m=2, n=1). 2*2*(2+1) = 12.
    # Since 12 is the first perimeter, and it's generated once, the count should be 1.
    assert solution(12) == 1

def test_solution_limit_exact_primitive_perimeter():
    """Test a limit exactly equal to a primitive perimeter (12)."""
    # FIX: Ensure that if L equals a primitive perimeter, it is counted exactly once.
    assert solution(12) == 1

def test_solution_limit_multiple_primitive_perimeters():
    """Test a limit that encompasses multiple primitive perimeters."""
    # FIX: Test a limit large enough to capture several perimeters, ensuring correct counting of frequency=1.
    # We need to find the next few perimeters.
    # m=2, n=1 -> P=12
    # m=2, n=3 -> gcd(2,3)=1. P=2*2*(2+3) = 20.
    # m=3, n=2 -> gcd(3,2)=1. P=2*3*(3+2) = 30.
    # m=4, n=1 -> gcd(4,1)=1. P=2*4*(4+1) = 40.
    # m=4, n=3 -> gcd(4,3)=1. P=2*4*(4+3) = 56.
    # m=5, n=2 -> gcd(5,2)=1. P=2*5*(5+2) = 70.
    # m=5, n=4 -> gcd(5,4)=1. P=2*5*(5+4) = 90.
    # m=6, n=1 -> gcd(6,1)=1. P=2*6*(6+1) = 84. (Wait, m=6, n=1 is skipped because n starts at (6%2)+1 = 1, but the loop is range((6%2)+1, 6, 2) -> range(1, 6, 2) -> n=1, 3, 5. gcd(6,1)=1, gcd(6,3)=3 (skip), gcd(6,5