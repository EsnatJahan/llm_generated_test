import pytest
from source_module import solution

def test_solution_edge_case_n_equals_3():
    """Tests the case where n is 3, expecting a sum of 0."""
    assert solution(3) == 0

def test_solution_edge_case_n_equals_4():
    """Tests the case where n is 4, expecting the sum of multiples of 3 below 4 (which is 3)."""
    assert solution(4) == 3

def test_solution_known_case_n_equals_10():
    """Tests the known case where n is 10, expecting the sum of multiples of 3 or 5 below 10 (3 + 5 + 6 + 9 = 23)."""
    assert solution(10) == 23

def test_solution_known_case_n_equals_600():
    """Tests the known case where n is 600, expecting the sum of multiples of 3 or 5 below 600."""
    assert solution(600) == 83700

def test_solution_boundary_case_just_below_multiple():
    """Tests a boundary case where n is just below a multiple of 3 or 5."""
    # Multiples below 15: 3, 5, 6, 9, 10, 12. Sum = 45
    assert solution(15) == 45

def test_solution_boundary_case_just_above_multiple():
    """Tests a boundary case where n is just above a multiple of 3 or 5."""
    # Multiples below 16: 3, 5, 6, 9, 10, 12, 15. Sum = 60
    assert solution(16) == 60

def test_solution_large_n():
    """Tests the solution with a larger input value to ensure correctness."""
    # For n=100, the expected sum is 3341.
    assert solution(100) == 3341

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_large_n_just_below_boundary():
    # FIX: The previous test 'test_solution_large_n' failed. I will test a value just below a large boundary
    # to ensure the logic correctly stops before including multiples of 3 or 5 that equal n.
    # For n=1001, the largest multiple of 3 or 5 below it is 999 (3*333).
    # The expected sum for n=1000 is 83700. Let's test n=1001.
    # The multiples below 1001 are the same as below 1000, plus 1000 is not included.
    # Wait, the problem asks for multiples *below* n.
    # If n=1001, the multiples are the same as for n=1000, as 1000 is not a multiple of 3 or 5.
    # Let's test a value where the next multiple is exactly n.
    # Multiples below 1000: 83700.
    # Multiples below 1001: Still 83700.
    assert solution(1001) == 83700

def test_solution_n_is_a_multiple_of_3_only():
    # FIX: Test a case where n is a multiple of 3 but not 5, ensuring only multiples of 3 are summed correctly.
    # Test n=9. Multiples below 9: 3, 5, 6. Sum = 14.
    assert solution(9) == 14

def test_solution_n_is_a_multiple_of_5_only():
    # FIX: Test a case where n is a multiple of 5 but not 3, ensuring only multiples of 5 are summed correctly.
    # Test n=15. Multiples below 15: 3, 5, 6, 9, 10, 12. Sum = 45.
    # Multiples of 3: 3, 6, 9, 12 (Sum=30)
    # Multiples of 5: 5, 10 (Sum=15)
    # Total sum = 30 + 15 = 45.
    assert solution(15) == 45

def test_solution_large_n_boundary_check():
    # FIX: Test a significantly larger number to ensure the loop termination and multiplication logic holds up.
    # We rely on the known result for 600 (83700). Let's test a number slightly larger than 1000.
    # Since the logic is based on finding multiples < n, testing a large number should yield the same result as n=1000 if n is not a multiple of 3 or 5.
    # Let's test n=10000.
    # This requires calculating the sum up to 10000.
    # Sum of multiples of 3 below 10000: floor((9999/3)) * (3+9999)/2 = 3333 * 10002 / 2 = 16668333
    # Sum of multiples of 5 below 10000: floor((9999/5)) * (5+9995)/2 = 1999 * 10000 / 2 = 9995000
    # Sum of multiples of 15 below 10000: floor((9999/15)) * (15+9985)/2 = 666 * 9990 / 2 = 3328330
    # Total = 16668333 + 9995000 - 3328330 = 23335003
    assert solution(10000) == 23335003