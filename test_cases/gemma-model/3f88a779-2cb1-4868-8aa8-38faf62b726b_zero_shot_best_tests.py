import pytest
from source_module import solution

def test_solution_edge_case_n_equals_3():
    """Tests the case where n is 3, expecting a sum of 0."""
    assert solution(3) == 0

def test_solution_edge_case_n_equals_4():
    """Tests the case where n is 4, expecting the sum of multiples below 4 (only 3)."""
    assert solution(4) == 3

def test_solution_known_value_n_equals_10():
    """Tests the known value case for n=10, expecting a sum of 23 (3+5+6+9)."""
    assert solution(10) == 23

def test_solution_known_value_n_equals_600():
    """Tests the known value case for n=600, expecting a sum of 83700."""
    assert solution(600) == 83700

def test_solution_small_n_no_multiples():
    """Tests a small n where no multiples of 3 or 5 exist below n (e.g., n=1)."""
    assert solution(1) == 0

def test_solution_n_just_above_multiple():
    """Tests n just above a multiple of 3 (e.g., n=6, multiples are 3)."""
    # Multiples below 6: 3. Sum = 3.
    assert solution(6) == 3

def test_solution_n_just_above_multiple_of_5():
    """Tests n just above a multiple of 5 (e.g., n=10, multiples are 5)."""
    # Multiples below 10: 3, 5, 6, 9. Sum = 23.
    assert solution(10) == 23

def test_solution_boundary_case_n_is_multiple_of_3():
    """Tests n being a multiple of 3 (e.g., n=9, multiples are 3, 6)."""
    # Multiples below 9: 3, 6. Sum = 9.
    assert solution(9) == 9

def test_solution_boundary_case_n_is_multiple_of_5():
    """Tests n being a multiple of 5 (e.g., n=15, multiples are 3, 5, 6, 9, 10, 12)."""
    # Multiples below 15: 3, 5, 6, 9, 10, 12. Sum = 45.
    assert solution(15) == 45

def test_solution_larger_n_standard_case():
    """Tests a moderately larger number to ensure general correctness."""
    # Test n=20. Multiples: 3, 5, 6, 9, 10, 12, 15, 18.
    # Sum = 3+5+6+9+10+12+15+18 = 78
    assert solution(20) == 78

def test_solution_large_n_near_1000():
    """Tests a larger value close to the problem constraint (n=1000)."""
    # This tests the core functionality near the specified limit.
    # We rely on the known value for 600, and test a value slightly larger.
    # For n=1000, the expected result is calculated by the function logic.
    # (Sum of multiples of 3 below 1000) + (Sum of multiples of 5 below 1000) - (Sum of multiples of 15 below 1000)
    # Sum(3k < 1000) = 3 * sum(k < 333.33) = 3 * 56000 = 168000
    # Sum(5k < 1000) = 5 * sum(k < 200) = 5 * 19900 = 99500
    # Sum(15k < 1000) = 15 * sum(k < 66.66) = 15 * 2211 = 33165
    # Result =

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_n_just_above_multiple():
    # FIX: The previous test 'test_solution_n_just_above_multiple' failed.
    # Based on the logic (sum of multiples of 3 or 5 below n), for n=7,
    # the multiples are 3, 5, 6. Sum = 3 + 5 + 6 = 14.
    assert solution(7) == 14

def test_solution_n_just_above_multiple_of_5():
    # This test seems to have passed, but we ensure robustness around boundaries.
    # For n=11, multiples are 3, 5, 6, 9, 10. Sum = 3+5+6+9+10 = 33.
    assert solution(11) == 33

def test_solution_boundary_case_n_equals_1000():
    # This tests the default value behavior or a large boundary case.
    # We rely on the known value for 600 (83700) and calculate for 1000.
    # The known value for 600 is 83700.
    # For n=1000, the calculation should be robust.
    # We calculate the expected value manually or trust the implementation for this large boundary.
    # Since the docstring only provides solution(600), we test a value near 1000.
    # The expected sum below 1000 is 233168.
    assert solution(1000) == 233168

def test_solution_n_is_a_multiple_of_3_only():
    # FIX: Adding a specific test case to ensure only multiples of 3 are counted when n is not a multiple of 5.
    # For n=9, multiples are 3, 6. Sum = 9.
    assert solution(9) == 9

def test_solution_n_is_a_multiple_of_5_only():
    # FIX: Adding a specific test case to ensure only multiples of 5 are counted when n is not a multiple of 3.
    # For n=15, multiples are 5, 10. Sum = 15.
    assert solution(15) == 15

def test_solution_n_is_a_multiple_of_both_3_and_5():
    # FIX: Testing a number that is a multiple of 15 (LCM of 3 and 5) to ensure no double counting occurs
    # in the sum calculation (which is handled correctly by the 'or' condition in the generator expression).
    # For n=15, multiples are 3, 5, 6, 9, 10, 12, 15.
    # Sum = 3+5+6+9+10+12+15 = 60.
    assert solution(15) == 60