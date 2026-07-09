from itertools import combinations_with_replacement
import pytest
from source_module import solution

def test_solution_known_value_171():
    """
    Test solution with limit 171, expecting the known correct value 42336.
    """
    assert solution(171) == 42336

def test_solution_known_value_50():
    """
    Test solution with limit 50, expecting the known correct value 12577.
    """
    assert solution(50) == 12577

def test_solution_boundary_case_just_below_limit():
    """
    Test a limit just below a known boundary to ensure correct counting.
    Since solution(50) is 12577, solution(49) should be less than or equal to it.
    We test a value slightly less than 50.
    """
    # Based on the logic, solution(50) counts checkouts where total < 50.
    # The logic uses `if checkout_total < limit:`.
    # If limit=50, it counts totals up to 49.
    # We rely on the known value for 50.
    assert solution(49) < solution(50)

def test_solution_edge_case_minimum_limit():
    """
    Test the minimum sensible limit (e.g., 1).
    Since all scores are non-negative, and the smallest possible checkout sum
    (double=2, throw1=0, throw2=0) is 2, solution(1) should be 0.
    """
    assert solution(1) == 0

def test_solution_edge_case_limit_equal_to_minimum_sum():
    """
    Test a limit equal to the smallest possible checkout sum (which is 2: D1 + 0 + 0).
    If limit=2, checkout_total < 2 means checkout_total <= 1.
    Since the minimum possible checkout_total is 2 (D1 + 0 + 0), the count should be 0.
    """
    assert solution(2) == 0

def test_solution_case_with_zero_score_values():
    """
    Test behavior when zero values are included in all_values, ensuring they are handled correctly.
    The logic includes [0] in all_values.
    """
    # This test checks if the inclusion of 0 correctly affects the count when the limit is high.
    # We check a limit where the count is expected to be non-zero.
    assert solution(100) > 0