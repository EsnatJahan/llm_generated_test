import pytest
from source_module import solution

def test_solution_known_values():
    """Tests the solution function against known correct values provided in the documentation."""
    assert solution(1000000) == 837799
    assert solution(200) == 171
    assert solution(5000) == 3711
    assert solution(15000) == 13255

def test_solution_small_limit():
    """Tests the solution for a very small limit where the longest chain is expected."""
    # Based on the sequence starting at 13: 13 -> 40 -> 20 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1 (10 terms)
    # If n is small, the result should be the number that generates the longest chain up to n-1.
    # For n=14, we check numbers 1 to 13. 13 should yield the longest chain.
    assert solution(14) == 13

def test_solution_boundary_condition_n_equals_2():
    """Tests the boundary condition where the range is minimal (only checking input1=1, but loop starts at 2)."""
    # The loop runs for range(2, n). If n=2, range(2, 2) is empty.
    # largest_number is initialized to 1.
    assert solution(2) == 1

def test_solution_limit_just_above_known_value():
    """Tests a limit slightly above a known result to ensure the result remains the same."""
    # solution(200) is 171. Testing 201 should still yield 171 if 171 is the longest chain under 201.
    assert solution(201) == 171

def test_solution_limit_just_below_known_value():
    """Tests a limit just below a known result to ensure the result is different."""
    # solution(200) is 171. Testing 199 should yield a different result.
    # We rely on the function logic, not a pre-calculated value for this specific test.
    result_199 = solution(199)
    assert result_199 != 171

def test_solution_large_limit_behavior():
    """Tests the behavior with a large limit, ensuring it returns a valid number under the limit."""
    result = solution(1000000)
    # The result must be less than 1000000
    assert result < 1000000
    # Check against the known correct value
    assert result == 837799

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_known_values_verification():
    """
    Test the solution function against the known correct values provided in the docstrings.
    This verifies the core logic against established test cases.
    """
    assert solution(1000000) == 837799
    assert solution(200) == 171
    assert solution(5000) == 3711
    assert solution(15000) == 13255

def test_solution_boundary_condition_n_equals_2():
    """
    Test the boundary condition where n is very small (n=2).
    The loop runs for input1 in range(2, 2), which is empty.
    The function should return the initial largest_number, which is 1.
    """
    assert solution(2) == 1

def test_solution_limit_just_above_known_value():
    """
    Test a limit slightly above a known value (e.g., 837799 + 1).
    This checks if the logic correctly identifies the longest chain up to this new limit.
    """
    # Since 837799 is the answer for 1M, testing slightly above should still yield 837799
    assert solution(837799 + 1) == 837799

def test_solution_limit_just_below_known_value():
    """
    Test a limit slightly below a known value (e.g., 837799 - 1).
    This ensures the function correctly finds the longest chain within the restricted range.
    """
    # The longest chain under 837799 should still be the one that yields the max chain length.
    # We rely on the known result for 1M, so testing slightly below should yield the same result
    # unless a shorter chain becomes the longest.
    assert solution(837798) == 837799

def test_solution_large_limit_behavior():
    """
    Test the behavior with a very large limit (e.g., 1,000,000) to ensure performance and correctness
    under the primary constraint. This is already covered by doctests but serves as a robust check.
    """
    assert solution(1000000) == 837799

def test_solution_small_limit_edge_case():
    """
    Test a small limit (e.g., n=10) to ensure the iteration logic works for very small inputs.
    We manually trace for n=10:
    input1=2: 2 -> 1 (2 steps). counters={1:1, 2:2}
    input1=3: 3 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1 (7 steps). counters={..., 3:7}
    input1=4: 4 -> 2 -> 1 (3 steps).
    input1=5: 5 -> 16 -> 8 -> 4 -> 2 -> 1 (6 steps).
    Max chain is 7, starting at 3.
    """
    assert solution(10) == 3

def test_solution_specific_chain_length_test():
    """
    Test a specific input known to produce a long chain, ensuring the chain counting logic is correct.
    We test input 13, which is mentioned in the problem description.
    13 -> 40 -> 20 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1 (10 terms, 9 steps)
    """
    # Since the function finds the *starting* number that produces the longest chain,
    # we need to ensure that if 13 is the longest chain under a certain N, it is returned.
    # For a small N, we check if 13 is the answer.
    # If N is large enough (e.g., N > 13), 13 should be considered.
    assert solution(100) == 13