import pytest
from source_module import solution


def test_solution_edge_case_n_equals_3():
    """Tests the solution for n=3, expecting 0 as per doctest."""
    assert solution(3) == 0

def test_solution_edge_case_n_equals_4():
    """Tests the solution for n=4, expecting 3 (only multiple of 3 below 4 is 3)."""
    assert solution(4) == 3

def test_solution_known_value_n_equals_10():
    """Tests the solution for n=10, expecting 23 as per doctest."""
    assert solution(10) == 23

def test_solution_known_value_n_equals_600():
    """Tests the solution for n=600, expecting 83700 as per doctest."""
    assert solution(600) == 83700

def test_solution_normal_case_n_equals_1000():
    """Tests the solution for a standard boundary case n=1000."""
    # Calculation check: The expected result for n=1000 is 233168
    assert solution(1000) == 233168

def test_solution_boundary_case_just_below_multiple():
    """Tests a case where n is just below a multiple of 3 or 5."""
    # Multiples below 15: 3, 5, 6, 9, 10, 12. Sum = 45
    assert solution(15) == 45

def test_solution_boundary_case_just_above_multiple():
    """Tests a case where n is just above a multiple of 3 or 5."""
    # Multiples below 16: 3, 5, 6, 9, 10, 12, 15. Sum = 60
    assert solution(16) == 60

def test_solution_large_n_performance_check():
    """Tests the solution with a larger number to ensure correctness."""
    # Testing a larger value, e.g., n=10000
    # Expected sum for n=10000 is 3338333
    assert solution(10000) == 3338333

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_negative_input_handling():
    # FIX: Test behavior when n is less than or equal to 0, although problem context implies n >= 1.
    # The range(n) for n <= 0 will be empty, so the sum should be 0.
    assert solution(0) == 0
    assert solution(-5) == 0

def test_solution_n_is_large_but_not_boundary():
    # FIX: Test a moderately large number that is not a known test case, ensuring the logic holds for larger ranges.
    # We calculate the expected sum for n=100.
    # Multiples of 3 below 100: 3, 6, ..., 99 (33 terms). Sum = 3 * (1 + 2 + ... + 33) = 3 * (33 * 34 / 2) = 3 * 561 = 1683
    # Multiples of 5 below 100: 5, 10, ..., 95 (19 terms). Sum = 5 * (1 + 2 + ... + 19) = 5 * (19 * 20 / 2) = 5 * 190 = 950
    # Multiples of 15 below 100: 15, 30, ..., 90 (6 terms). Sum = 15 * (1 + 2 + ... + 6) = 15 * 21 = 315
    # Total sum = 1683 + 950 - 315 = 2318
    expected_sum = 2318
    assert solution(100) == expected_sum

def test_solution_boundary_case_just_below_multiple_of_3():
    # FIX: Test n right before a multiple of 3 (e.g., n=99). The last multiple included should be 99.
    # Sum up to 99 should be the sum up to 99, which is 1683 (calculated above for n=100, but we need to check 99).
    # Multiples of 3 below 99: 3, 6, ..., 96 (32 terms). Sum = 3 * (32 * 33 / 2) = 3 * 528 = 1584
    # Multiples of 5 below 99: 5, 10, ..., 95 (19 terms). Sum = 950
    # Multiples of 15 below 99: 15, 30, ..., 90 (6 terms). Sum = 315
    # Total sum = 1584 + 950 - 315 = 2219
    expected_sum = 2219
    assert solution(99) == expected_sum

def test_solution_boundary_case_just_above_multiple_of_5():
    # FIX: Test n right after a multiple of 5 (e.g., n=100). The last multiple included should be 95.
    # This is covered by solution(100) == 2318, but we test n=101 to ensure the boundary logic is robust.
    # For n=101, the set of numbers is the same as for n=100, as 100 is not included.
    # Expected sum for n=101 should be the same as solution(100).
    expected_sum = 2318
    assert solution(101) == expected_sum

def test_solution_n_is_a_multiple_of_3():
    # FIX: Test when n itself is a multiple of 3 (e.g., n=99). The range stops *before* n.
    # This is covered by test_solution_boundary_case_just_below_multiple_of_3, but explicitly testing n=99 confirms the range behavior.
    # Expected sum for n=99 is 2219.
    expected_sum = 2219
    assert solution(99) == expected_sum