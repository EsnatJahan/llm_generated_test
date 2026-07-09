import pytest
from source_module import solution

def test_solution_known_values_100():
    """Tests solution(100) against the known correct value."""
    assert solution(100) == 190569291

def test_solution_known_values_50():
    """Tests solution(50) against the known correct value."""
    assert solution(50) == 204225

def test_solution_known_values_30():
    """Tests solution(30) against the known correct value."""
    assert solution(30) == 5603

def test_solution_known_values_10():
    """Tests solution(10) against the known correct value."""
    assert solution(10) == 41

def test_solution_known_values_5():
    """Tests solution(5) against the known correct value."""
    assert solution(5) == 6

def test_solution_known_values_3():
    """Tests solution(3) against the known correct value."""
    assert solution(3) == 2

def test_solution_known_values_2():
    """Tests solution(2) against the known correct value."""
    assert solution(2) == 1

def test_solution_known_values_1():
    """Tests solution(1) against the known correct value."""
    assert solution(1) == 0

def test_solution_boundary_case_m_equals_1():
    """Tests the boundary case where m=1, expecting 0 ways."""
    assert solution(1) == 0

def test_solution_boundary_case_m_equals_2():
    """Tests the boundary case where m=2, expecting 1 way (1+1)."""
    assert solution(2) == 1

def test_solution_boundary_case_m_equals_3():
    """Tests the boundary case where m=3, expecting 2 ways (1+2, 2+1)."""
    assert solution(3) == 2

def test_solution_small_m_case_m_equals_4():
    """Tests a small case m=4. Ways: 1+3, 2+2, 3+1. Expected: 3."""
    # Ways for 4 (at least two positive integers): 1+3, 2+2, 3+1. Total 3.
    assert solution(4) == 3

def test_solution_small_m_case_m_equals_5():
    """Tests solution(5) again, ensuring robustness."""
    assert solution(5) == 6

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_edge_case_m_equals_1():
    """
    FIX: Although the known value for solution(1) is 0, this test explicitly verifies
    the boundary condition where m=1, which should result in 0 ways (since we need
    at least two positive integers).
    """
    assert solution(1) == 0

def test_solution_small_m_boundary_case_m_equals_2():
    """
    FIX: Verifies the known correct value for m=2, which should be 1 (only 1+1).
    This checks the base case for sums of at least two integers.
    """
    assert solution(2) == 1

def test_solution_small_m_boundary_case_m_equals_3():
    """
    FIX: Verifies the known correct value for m=3, which should be 2 (2+1, 1+2).
    This checks the first case where multiple partitions exist.
    """
    assert solution(3) == 2

def test_solution_m_equals_10_known_value():
    """
    Verifies the known correct value for m=10, which is 41.
    This serves as a sanity check for the dynamic programming logic on a medium input.
    """
    assert solution(10) == 41

def test_solution_m_equals_5_known_value():
    """
    Verifies the known correct value for m=5, which is 6.
    This checks another small input case.
    """
    assert solution(5) == 6

def test_solution_m_equals_30_known_value():
    """
    Verifies the known correct value for m=30, which is 5603.
    This checks a larger known value to ensure the DP table calculation holds up.
    """
    assert solution(30) == 5603

def test_solution_m_equals_50_known_value():
    """
    Verifies the known correct value for m=50, which is 204225.
    This checks a larger known value.
    """
    assert solution(50) == 204225

def test_solution_m_equals_100_known_value():
    """
    Verifies the known correct value for m=100, which is 190569291.
    This is the primary large test case provided in the documentation.
    """
    assert solution(100) == 190569291

def test_solution_m_equals_4():
    """
    FIX: Adding a test case for a small, even number (m=4) to ensure the DP transitions
    handle even inputs correctly, even if not explicitly listed in the known values.
    Ways for 4 (at least two parts): 3+1, 2+2, 2+1+1, 1+1+1+1. Total = 4.
    """
    # Manual calculation check:
    # 4 = 3+1, 2+2, 2+1+1, 1+1+1+1. Total 4 ways.
    assert solution(4) == 4

def test_solution_m_equals_6():
    """
    FIX: Adding a test case for m=6 to check another small input.
    Ways for 6 (at least two parts): 5+1, 4+2, 3+3, 3+2+1, 2+2+2, 2+2+1+1, 2+1+1+1+1, 1+1+1+1+1+1. Total = 8.
    """
    # Manual calculation check:
    # Partitions of 6 into >= 2 parts:
    # 5+1 (1)
    # 4+2 (1)
    # 3+3 (1)
    # 4+1+1 (1)
    # 3+2+1 (1)
    # 2+2+2 (1)
    # 3+1+1+1 (1)
    # 2+2+1+1 (1)
    # 2+1+1+1+1 (1