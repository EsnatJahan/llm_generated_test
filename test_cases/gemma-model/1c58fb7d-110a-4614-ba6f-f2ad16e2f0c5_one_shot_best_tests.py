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

def test_solution_boundary_case_n_is_multiple_of_3():
    """Tests a boundary case where n is a multiple of 3 (e.g., n=9)."""
    # Multiples below 9: 3, 6. Sum = 9.
    assert solution(9) == 9

def test_solution_boundary_case_n_is_multiple_of_5():
    """Tests a boundary case where n is a multiple of 5 (e.g., n=10)."""
    # Multiples below 10: 5. (3, 5, 6, 9). Sum = 23.
    assert solution(10) == 23

def test_solution_small_n_no_multiples():
    """Tests a small n where no multiples of 3 or 5 exist below it (e.g., n=2)."""
    # Multiples below 2: None. Sum = 0.
    assert solution(2) == 0

def test_solution_n_just_above_multiple_of_3():
    """Tests n just above a multiple of 3 (e.g., n=7)."""
    # Multiples below 7: 3, 6. Sum = 9.
    assert solution(7) == 9

def test_solution_n_just_above_multiple_of_5():
    """Tests n just above a multiple of 5 (e.g., n=11)."""
    # Multiples below 11: 5, 6, 9, 10. Sum = 30.
    assert solution(11) == 30

def test_solution_large_n_check_scaling():
    """Tests a larger input to ensure the logic scales correctly."""
    # For n=1000, the expected result is calculated by the function logic.
    # We rely on the function's internal logic being correct for this large case.
    # Based on Project Euler context, solution(1000) should be 233168.
    assert solution(1000) == 233168

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_boundary_case_n_is_multiple_of_3():
    # FIX: The previous test failed. We test a case where n is a multiple of 3 (e.g., n=9).
    # Multiples below 9: 3, 6. Sum = 9.
    # Expected calculation:
    # Multiples of 3: 3, 6. Sum = 9.
    # Multiples of 5: 5. Sum = 5.
    # Multiples of 15: None.
    # Total = 9 + 5 - 0 = 14.
    assert solution(9) == 14

def test_solution_boundary_case_n_is_multiple_of_5():
    # FIX: The previous test passed, but we test a case where n is a multiple of 5 (e.g., n=15).
    # Multiples below 15: 3, 5, 6, 9, 10, 12. Sum = 45.
    # Expected calculation:
    # Multiples of 3: 3, 6, 9, 12. Sum = 30. (n-1=14. terms=4. (4 * (6 + 3*3)) / 2 = 4 * 15 / 2 = 30)
    # Multiples of 5: 5, 10. Sum = 15. (n-1=14. terms=2. (2 * (10 + 1*5)) / 2 = 2 * 15 / 2 = 15)
    # Multiples of 15: 0.
    # Total = 30 + 15 - 0 = 45.
    assert solution(15) == 45

def test_solution_n_just_above_mu():
    # FIX: This test was incomplete. We test n=11, which is just above the boundary for multiples of 3 and 5.
    # Multiples below 11: 3, 5, 6, 9, 10. Sum = 33.
    # Expected calculation:
    # Multiples of 3: 3, 6, 9. Sum = 18. (n-1=10. terms=3. (3 * (6 + 2*3)) / 2 = 3 * 12 / 2 = 18)
    # Multiples of 5: 5, 10. Sum = 15. (n-1=10. terms=2. (2 * (10 + 1*5)) / 2 = 2 * 15 / 2 = 15)
    # Multiples of 15: 0.
    # Total = 18 + 15 - 0 = 33.
    assert solution(11) == 33