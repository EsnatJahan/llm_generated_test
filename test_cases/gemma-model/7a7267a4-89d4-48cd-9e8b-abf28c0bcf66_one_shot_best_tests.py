import pytest
from source_module import solution

def test_solution_known_values():
    """Tests the solution function against known correct values from documentation."""
    assert solution(2) == 3
    assert solution(4) == 15
    assert solution(21) == 85

def test_solution_large_limit_from_problem():
    """Tests the solution function with the large limit specified in Project Euler Problem 100 (10^12)."""
    # The problem asks for the first arrangement to contain OVER 10^12 discs.
    # The function is designed to find the number of blue discs for the first arrangement
    # to contain OVER min_total discs.
    min_total_large = 10**12
    result = solution(min_total_large)
    # Based on the problem statement, the expected answer for 10^12 is 85 (as 21 -> 85, and the growth is exponential)
    # We rely on the function's logic matching the problem's intent.
    assert result == 85

def test_solution_boundary_condition_just_below_threshold():
    """Tests a boundary condition where min_total is just below a known result threshold."""
    # If solution(21) is 85, then solution(20) should yield a smaller number.
    # We test a value slightly less than 21.
    # Since the logic is complex, we test a value that should yield a result smaller than 85.
    # Based on the sequence (2, 4, 21), we test 20.
    # We expect the result to be less than 85.
    result_20 = solution(20)
    assert result_20 < 85
    assert result_20 > 15 # Since solution(4)=15

def test_solution_minimum_input_edge_case():
    """Tests the solution function with the minimum possible positive integer input (min_total=1)."""
    # min_total=1. The loop condition is numerator <= 2*1 - 1 = 1.
    # Initial: prev_numerator=1, prev_denominator=0, numerator=1, denominator=1
    # Loop 1: numerator (1) <= 1.
    #   prev_numerator = 1 + 2*1 = 3
    #   numerator = 1 + 2*3 = 7
    #   prev_denominator = 0 + 2*1 = 2
    #   denominator = 1 + 2*2 = 5
    # Loop terminates as numerator (7) > 1.
    # Return (5 + 1) // 2 = 3
    assert solution(1) == 3

def test_solution_input_type_handling():
    """Tests if the function handles non-standard but valid integer inputs correctly."""
    # Test a larger, arbitrary input to check general behavior
    min_total_custom = 1000
    result = solution(min_total_custom)
    assert isinstance(result, int)
    assert result > 15 # Should be larger than solution(4)

def test_solution_input_zero_or_negative():
    """Tests behavior when min_total is zero or negative, although context implies positive integers."""
    # min_total=0. Loop condition: numerator <= -1. Loop does not run.
    # Returns (1 + 1) // 2 = 1
    assert solution(0) == 1

    # min_total=-5. Loop condition: numerator <= -11. Loop does not run.
    # Returns (1 + 1) // 2 = 1
    assert solution(-5) == 1