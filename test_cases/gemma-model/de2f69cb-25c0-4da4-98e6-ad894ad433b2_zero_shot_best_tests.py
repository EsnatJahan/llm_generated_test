import pytest
from source_module import solution

def test_solution_with_default_limit():
    """
    Tests the solution function with the default limit (28123) to check against the known correct value.
    """
    expected_result = 4179871
    assert solution() == expected_result

def test_solution_with_smaller_limit():
    """
    Tests the solution function with a smaller limit to verify logic on a smaller scale.
    We need to manually calculate or infer the expected result for a smaller limit,
    as the exact expected value for smaller limits is not provided in the prompt.
    Let's test a very small limit where we can manually verify the logic.
    For limit=12:
    Abundant numbers up to 12: 12 (sum_divs[12] = 1+2+3+4+6 = 16 > 12)
    Sums of two abundant numbers: None possible up to 12.
    Numbers that cannot be written as sum of two abundant numbers: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12.
    Sum = 1+2+...+12 = 78.
    """
    limit = 12
    # Based on manual check for limit=12, the sum should be 78.
    expected_result = 78
    assert solution(limit=limit) == expected_result

def test_solution_with_limit_just_above_smallest_abundant():
    """
    Tests the solution function with a limit just above the smallest abundant number (12).
    Limit = 13. Abundant: {12}.
    Sums of two abundant numbers: {12+12=24 (out of range)}. None possible up to 13.
    Numbers that cannot be written as sum of two abundant numbers: 1, 2, ..., 13.
    Sum = 13 * 14 / 2 = 91.
    """
    limit = 13
    expected_result = 91
    assert solution(limit=limit) == expected_result

def test_solution_with_limit_just_below_next_abundant_sum():
    """
    Tests the solution function with a limit where the first sum of two abundant numbers (24) is included.
    Limit = 23. Abundant: {12}.
    Sums of two abundant numbers: None possible up to 23.
    Numbers that cannot be written as sum of two abundant numbers: 1, 2, ..., 23.
    Sum = 23 * 24 / 2 = 276.
    """
    limit = 23
    expected_result = 276
    assert solution(limit=limit) == expected_result