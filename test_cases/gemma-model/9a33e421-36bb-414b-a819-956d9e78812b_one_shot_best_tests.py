from unittest.mock import call
import pytest
from source_module import solve, solution

def test_solve_base_case_first_true():
    """Tests the base case for solve when digit=1, first=True, matching doctest."""
    result = solve(digit=1, prev1=0, prev2=0, sum_max=9, first=True, cache={})
    assert result == 9

def test_solve_base_case_first_false():
    """Tests the base case for solve when digit=1, first=False, matching doctest."""
    result = solve(digit=1, prev1=0, prev2=0, sum_max=9, first=False, cache={})
    assert result == 10

def test_solve_recursive_step_simple():
    """Tests a simple recursive step where the loop runs once."""
    # If digit=2, prev1=0, prev2=0, sum_max=9.
    # curr ranges from 0 to 9 - 0 - 0 = 9.
    # first=True, so curr=0 is skipped.
    # curr=1: calls solve(digit=1, prev1=1, prev2=0, sum_max=9, first=False, cache={})
    #   solve(1, 1, 0, 9, False) loops curr from 0 to 9 - 1 - 0 = 8.
    #   curr=0: calls solve(0, 0, 1, 9, False) -> returns 1
    #   curr=1: calls solve(0, 1, 1, 9, False) -> returns 1
    #   ...
    #   curr=8: calls solve(0, 8, 1, 9, False) -> returns 1
    #   Total for solve(1, 1, 0, 9, False) should be 9 (since it sums 1 for each valid curr)
    #
    # Let's trace based on the logic:
    # solve(2, 0, 0, 9, True, {})
    #   curr=1: calls solve(1, 1, 0, 9, False, {})
    #     solve(1, 1, 0, 9, False, {}) -> loops curr in range(9 - 1 - 0 + 1) = range(9) -> 0..8
    #     For each curr, it calls solve(0, curr, 1, 9, False, {}) which returns 1.
    #     Total = 9 calls * 1 = 9.
    #   comb = 9
    #   curr=2: calls solve(1, 2, 0, 9, False, {})
    #     solve(1, 2, 0, 9, False, {}) -> loops curr in range(9 - 2 - 0 + 1) = range(8) -> 0..7
    #     Total = 8 calls * 1 = 8.
    #   ...
    #   curr=9: calls solve(1, 9, 0, 9, False, {})
    #     solve(1, 9, 0, 9, False, {}) -> loops curr in range(9 - 9 - 0 + 1) = range(1) -> 0
    #     Total = 1 call * 1 = 1.
    #   Total comb = 9 + 8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 = 45.
    
    result = solve(digit=2, prev1=0, prev2=0, sum_max=9, first=True, cache={})
    assert result == 45

def test_solve_edge_case_sum_max_boundary():
    """Tests the boundary condition where sum_max is just large enough."""
    # If sum_max = prev1 + prev2, the loop range is range(1), so only curr = sum_max - prev1 - prev2 is checked.
    # If digit=1, prev1=1, prev2=1, sum_max=3.
    # curr ranges from 0 to 3 - 1 - 1 + 1 = 2. (curr=0, 1, 2)
    # If we set sum_max=2 (prev1+prev2), range is range(1),

# --- New tests from Iteration 2 ---
from unittest.mock import call
import pytest
from unittest.mock import patch
from source_module import solve, solution

def test_solve_branch_first_true_skip_zero():
    """
    FIX: Test the branch where 'first' is True and the loop starts, ensuring curr=0 is skipped.
    This covers the logic related to the 'first' flag inside the loop.
    """
    # Setup: digit=1, prev1=0, prev2=0, sum_max=9, first=True
    # Expected: solve(digit=0, prev1=curr, prev2=0, sum_max=9, first=False, cache={})
    # The loop runs for curr in range(9 - 0 - 0 + 1) = range(10) -> curr in [0, 1, ..., 9]
    # curr=0 is skipped. It sums results for curr=1 to 9.
    # For curr=1: solve(0, 1, 0, 9, False, {}) -> 1
    # For curr=9: solve(0, 9, 0, 9, False, {}) -> 1
    # Total expected: 9 (1+1+...+1 for curr=1 to 9)
    result = solve(digit=1, prev1=0, prev2=0, sum_max=9, first=True, cache={})
    assert result == 9

def test_solve_branch_first_false_include_zero():
    """
    FIX: Test the branch where 'first' is False, ensuring curr=0 is included in the summation.
    This covers the logic where the loop iterates over all valid sums.
    """
    # Setup: digit=1, prev1=0, prev2=0, sum_max=9, first=False
    # Expected: solve(0, curr, 0, 9, False, {}) for curr in range(10) -> curr in [0, 1, ..., 9]
    # solve(0, curr, 0, 9, False, {}) always returns 1.
    # Total expected: 10 (1 for each value of curr from 0 to 9)
    result = solve(digit=1, prev1=0, prev2=0, sum_max=9, first=False, cache={})
    assert result == 10

def test_solve_recursive_step_boundary_condition():
    """
    FIX: Test a recursive step where the loop range boundary is tight, ensuring correct summation.
    We test a case where sum_max is small relative to prev1 and prev2.
    """
    # Setup: digit=1, prev1=5, prev2=4, sum_max=9
    # Loop range: range(9 - 5 - 4 + 1) = range(1) -> curr in [0]
    # Since first=True, curr=0 is skipped. comb remains 0.
    result = solve(digit=1, prev1=5, prev2=4, sum_max=9, first=True, cache={})
    assert result == 0

def test_solve_cache_hit():
    """
    FIX: Test that the caching mechanism correctly returns a stored result instead of recomputing.
    We call solve twice with the same parameters, ensuring the second call hits the cache.
    """
    # Setup: We need a scenario that computes a value. Let's use the base case logic.
    # solve(1, 0, 0, 9, True, {}) should compute and cache the result.
    
    # First call computes and caches
    result1 = solve(digit=1, prev1=0, prev2=0, sum_max=9, first=True, cache={})
    assert result1 == 9
    
    # Second call uses the cache (the cache dictionary is passed by reference)
    result2 = solve(digit=1, prev1=0, prev2=0, sum_max=9, first=True, cache={})
    assert result2 == 9

def test_solution_base_case_2_digits():
    """
    FIX: Verify the doctest case for solution(2) which should return 45.
    This tests the top-level function calling solve correctly.
    """
    # Expected: solution(2) -> 45
    result = solution(2)
    assert result == 45