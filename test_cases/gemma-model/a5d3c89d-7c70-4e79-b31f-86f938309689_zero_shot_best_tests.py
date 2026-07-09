import pytest
from source_module import solution

def test_solution_edge_case_n_less_than_3():
    """Tests the case where n is less than the first multiple (3)."""
    assert solution(3) == 0

def test_solution_boundary_case_n_is_multiple_of_3():
    """Tests when n is exactly a multiple of 3 (e.g., n=6). Multiples below 6 are 3."""
    # Multiples below 6: 3. Sum = 3.
    assert solution(6) == 3

def test_solution_boundary_case_n_is_multiple_of_5():
    """Tests when n is exactly a multiple of 5 (e.g., n=5). Multiples below 5 are 3, 5. Sum = 8."""
    # Multiples below 5: 3, 5. Sum = 8.
    assert solution(5) == 8

def test_solution_known_case_n_equals_10():
    """Tests the known case provided in the documentation: solution(10) should be 23."""
    assert solution(10) == 23

def test_solution_known_case_n_equals_600():
    """Tests the known large case provided in the documentation: solution(600) should be 83700."""
    assert solution(600) == 83700

def test_solution_negative_input():
    """Tests behavior with a negative input n, expecting 0 based on doctest."""
    assert solution(-7) == 0

def test_solution_normal_case_n_between_multiples():
    """Tests a normal case where n is between multiples of 3 and 5 (e.g., n=11)."""
    # Multiples below 11: 3, 5, 6, 9. Sum = 23.
    assert solution(11) == 23

def test_solution_case_with_only_multiples_of_3():
    """Tests a case where n is large enough to include multiples of 3 but not 5 (e.g., n=10)."""
    # Multiples below 10: 3, 6, 9. Sum = 18.
    assert solution(10) == 18

def test_solution_case_with_only_multiples_of_5():
    """Tests a case where n is large enough to include multiples of 5 but not 3 (e.g., n=15)."""
    # Multiples below 15: 5, 10. Sum = 15.
    assert solution(15) == 15

def test_solution_case_with_no_multiples():
    """Tests a case where n is small enough that no multiples of 3 or 5 exist below it (e.g., n=3)."""
    # Multiples below 3: None. Sum = 0.
    assert solution(3) == 0

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_boundary_case_n_is_multiple_of_3():
    # FIX: This test failed previously. We need to verify the sum calculation when n is a multiple of 3,
    # ensuring numbers strictly *below* n are included.
    # For n=9, multiples are 3, 6. Sum = 9.
    assert solution(9) == 9

def test_solution_boundary_case_n_is_multiple_of_5():
    # FIX: This test failed previously. We need to verify the sum calculation when n is a multiple of 5.
    # For n=10, multiples are 3, 5, 6, 9. Sum = 23 (as per docstring).
    assert solution(10) == 23

def test_solution_normal_case_n_between_multiples():
    # FIX: This test failed previously. Testing a case where n is between multiples of 3 and 5.
    # Test n=15. Multiples below 15: 3, 5, 6, 9, 10, 12. Sum = 45.
    assert solution(15) == 45

def test_solution_large_n_case():
    # FIX: Testing a larger number to ensure performance and correctness for larger inputs,
    # verifying the logic holds for a larger range.
    # For n=100, multiples are: 3, 5, 6, 9, 10, 12, 15, ..., 99.
    # Expected sum calculation:
    # Sum(multiples of 3 below 100) + Sum(multiples of 5 below 100) - Sum(multiples of 15 below 100)
    # Multiples of 3: 3, 6, ..., 99 (33 terms). Sum = 3 * (1 + 2 + ... + 33) = 3 * (33*34/2) = 3 * 561 = 1683
    # Multiples of 5: 5, 10, ..., 95 (19 terms). Sum = 5 * (1 + 2 + ... + 19) = 5 * (19*20/2) = 5 * 190 = 950
    # Multiples of 15: 15, 30, ..., 90 (6 terms). Sum = 15 * (1 + 2 + ... + 6) = 15 * 21 = 315
    # Total = 1683 + 950 - 315 = 2318
    assert solution(100) == 2318

def test_solution_negative_input():
    # FIX: This test passed previously, but we ensure the behavior for negative input is strictly 0,
    # as per the doctest solution(-7) -> 0.
    assert solution(-7) == 0

def test_solution_edge_case_n_less_than_3():
    # FIX: This test passed previously, ensuring that if n is less than the smallest multiple (3), the sum is 0.
    assert solution(1) == 0
    assert solution(2) == 0

def test_solution_case_with_only_multiples_of_3():
    # FIX: Testing a case where only multiples of 3 exist below n.
    # Test n=6. Multiples: 3. Sum = 3.
    assert solution(6) == 3