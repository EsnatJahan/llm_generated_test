from math import factorial
import pytest
from source_module import combinations, solution

def test_combinations_basic_case():
    """Tests combinations(5, 3) which should be 10 based on the problem description."""
    # 5C3 = 5! / (3! * 2!) = 120 / (6 * 2) = 10
    assert combinations(5, 3) == 10

def test_combinations_edge_case_r_equals_n():
    """Tests combinations where r equals n (nCn should be 1)."""
    # 5C5 = 5! / (5! * 0!) = 1
    assert combinations(5, 5) == 1

def test_combinations_edge_case_r_equals_0():
    """Tests combinations where r equals 0 (nC0 should be 1)."""
    # 5C0 = 5! / (0! * 5!) = 1
    assert combinations(5, 0) == 1

def test_combinations_edge_case_n_equals_1():
    """Tests combinations when n is 1."""
    # 1C0 = 1, 1C1 = 1
    assert combinations(1, 0) == 1
    assert combinations(1, 1) == 1

def test_combinations_edge_case_n_equals_0():
    """Tests combinations when n is 0 (0C0 should be 1)."""
    # 0C0 = 1
    assert combinations(0, 0) == 1

def test_combinations_larger_values():
    """Tests combinations with slightly larger numbers."""
    # 10C3 = 120, 10C5 = 252
    assert combinations(10, 3) == 120
    assert combinations(10, 5) == 252

def test_combinations_large_n_r_small():
    """Tests a case where n is larger but r is small."""
    # 100C1 = 100
    assert combinations(100, 1) == 100

def test_combinations_large_n_r_large():
    """Tests a case where n and r are moderately large."""
    # 20C10 = 184756
    assert combinations(20, 10) == 184756

def test_solution_correct_value():
    """Tests the solution function against the known correct value derived from doctests."""
    # solution() is expected to return 4075
    assert solution() == 4075

def test_solution_boundary_check_below_threshold():
    """
    Tests a scenario where the result should be 0 (or a small number)
    by checking a range where nCr is definitely <= 1e6.
    We test a small range, e.g., n=10.
    10C5 = 252, which is <= 1e6.
    """
    # Since solution iterates from n=1 to 100, we test a subset logic manually
    # to ensure the logic handles small numbers correctly if we could isolate it.
    # Since we cannot isolate the loop easily, we rely on the overall solution test,
    # but we can test a known small case manually if we were testing the loop logic.
    # For this test, we rely on the main solution test covering the full range.
    # We assert that a known small combination is not counted if it's below the threshold.
    assert combinations(10, 5) <= 1e6

def test_solution_boundary_check_above_threshold_small_n():
    """
    Tests a specific n where nCr is just above 1e6 to ensure counting starts correctly.
    We need to find an n where nC(n-1) or nC1 is > 1e6.
    100C1 = 100 (too small)
    We need to find the smallest n such that nC(n-1) > 1e6.
    100C2 = 4950 (too small)
    100C3 = 161700 (too small)
    100C4 = 3921225 (This should be counted)
    """
    # Since solution() is deterministic