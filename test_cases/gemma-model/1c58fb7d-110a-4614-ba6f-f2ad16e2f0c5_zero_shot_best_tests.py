import pytest
from source_module import solution

def test_solution_edge_case_n_equals_3():
    """Tests the boundary condition where n=3, expecting a sum of 0."""
    assert solution(3) == 0

def test_solution_edge_case_n_equals_4():
    """Tests the boundary condition where n=4, expecting the sum of multiples below 4 (which is just 3)."""
    assert solution(4) == 3

def test_solution_known_case_n_equals_10():
    """Tests a known case where n=10, expecting the sum to be 23."""
    assert solution(10) == 23

def test_solution_known_case_n_equals_600():
    """Tests a known large case where n=600, expecting the sum to be 83700."""
    assert solution(600) == 83700

def test_solution_normal_case_n_equals_15():
    """Tests a case where n=15. Multiples below 15 are 3, 5, 6, 9, 10, 12. Sum = 45."""
    # Multiples of 3: 3, 6, 9, 12 (Sum = 30)
    # Multiples of 5: 5, 10 (Sum = 15)
    # Multiples of 15: None below 15 (0)
    # Total = 30 + 15 = 45
    assert solution(15) == 45

def test_solution_normal_case_n_equals_20():
    """Tests a case where n=20. Multiples below 20 are 3, 5, 6, 9, 10, 12, 15, 18."""
    # Multiples of 3: 3, 6, 9, 12, 15, 18 (Sum = 63)
    # Multiples of 5: 5, 10, 15 (Sum = 30)
    # Multiples of 15: 15 (Sum = 15)
    # Expected sum = 63 + 30 - 15 = 78
    assert solution(20) == 78

def test_solution_large_n_case_n_equals_1000():
    """Tests the default case n=1000, expecting the result based on the problem statement."""
    # This tests the main functionality for a larger boundary.
    # Based on Project Euler Problem 1, the expected result for n=1000 is 233168.
    assert solution(1000) == 233168

def test_solution_boundary_case_just_below_multiple_of_3():
    """Tests a case just below a multiple of 3 (e.g., n=9). Should include multiples up to 6."""
    # Multiples below 9: 3, 5, 6. Sum = 14.
    assert solution(9) == 14

def test_solution_boundary_case_just_below_multiple_of_5():
    """Tests a case just below a multiple of 5 (e.g., n=10). Should include multiples up to 9."""
    # Multiples below 10: 3, 5, 6, 9. Sum = 23. (Matches doctest)
    assert solution(10) == 23

def test_solution_large_n_case_n_equals_1001():
    """Tests the case immediately following the boundary n=1000."""
    # Should include all multiples up to 1000.
    # Expected sum for n=1001 should be the same as solution(1000) + (if 1000 is multiple of 3 or 5, which it is not)
    # Since 1000 is not a multiple of 3 or 5, the sum should remain the same.
    assert solution(1001) == 233168