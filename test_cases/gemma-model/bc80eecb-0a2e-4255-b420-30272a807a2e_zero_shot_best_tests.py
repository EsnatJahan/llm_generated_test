import pytest
from source_module import solution

def test_solution_example_n_10():
    """Tests the solution for n=10, expecting the known result of 10."""
    assert solution(10) == 10

def test_solution_example_n_15():
    """Tests the solution for n=15, expecting the known result of 10."""
    assert solution(15) == 10

def test_solution_example_n_2():
    """Tests the solution for n=2, expecting the known result of 2."""
    assert solution(2) == 2

def test_solution_example_n_1():
    """Tests the solution for n=1, expecting the known result of 0."""
    assert solution(1) == 0

def test_solution_example_n_34():
    """Tests the solution for n=34, expecting the known result of 44."""
    assert solution(34) == 44

def test_solution_boundary_case_n_0():
    """Tests the boundary condition where n is 0, expecting a sum of 0."""
    # Fibonacci sequence starts 1, 2, 3, 5... None are <= 0.
    assert solution(0) == 0

def test_solution_boundary_case_n_1():
    """Tests the boundary condition for n=1, which should yield 0."""
    assert solution(1) == 0

def test_solution_boundary_case_n_2():
    """Tests the boundary condition for n=2, which includes the first even term (2)."""
    assert solution(2) == 2

def test_solution_case_just_below_even_term():
    """Tests a case where n is just below the first even Fibonacci number (2)."""
    assert solution(1) == 0

def test_solution_case_including_first_even_term():
    """Tests a case where n is exactly the first even Fibonacci number (2)."""
    assert solution(2) == 2

def test_solution_case_including_second_even_term():
    """Tests a case where n is large enough to include the second even Fibonacci number (8)."""
    # Sequence: 1, 2, 3, 5, 8, 13, 21, 34, 55, 89...
    # Even terms <= 8: 2, 8. Sum = 10.
    assert solution(8) == 10

def test_solution_case_including_third_even_term():
    """Tests a case where n is large enough to include the third even Fibonacci number (34)."""
    # Even terms <= 34: 2, 8, 34. Sum = 44.
    assert solution(34) == 44

def test_solution_case_just_below_next_even_term():
    """Tests a case where n is just below the next even Fibonacci number (55)."""
    # Even terms <= 55: 2, 8, 34. Sum = 44.
    assert solution(54) == 44

def test_solution_case_including_next_even_term():
    """Tests a case where n is large enough to include the next even Fibonacci number (55)."""
    # Even terms <= 55: 2, 8, 34. Sum = 44. (55 is odd)
    assert solution(55) == 44

def test_solution_case_large_n_to_check_logic():
    """Tests a larger input to ensure the iterative logic holds up."""
    # The sequence continues: 89, 144, 233, 377, 610...
    # Even terms <= 1000: 2, 8, 34, 144. Sum = 188.
    assert solution(1000) == 188

def test_solution_large_n_to_check_boundary():
    """Tests a larger input near the boundary of the problem description (4,000,000)."""
    # This tests the performance/correctness up to the specified limit.
    # The actual result for 4,000,000 is 4613732.

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_large_n_boundary():
    """
    FIX: Test a larger boundary case slightly above a known sequence point to ensure
    the loop termination and summation logic holds correctly.
    Fib sequence: 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, ...
    Even terms <= 144: 2 + 8 + 34 + 144 = 188.
    """
    # Expected calculation for n=144: 2 + 8 + 34 + 144 = 188
    assert solution(144) == 188

def test_solution_n_just_below_even_term():
    """
    FIX: Test a value just below the next even Fibonacci number (89 -> 144).
    If n=88, the sum should be 2 + 8 + 34 = 44.
    """
    # Expected calculation for n=88: 2 + 8 + 34 = 44
    assert solution(88) == 44

def test_solution_n_just_above_even_term():
    """
    FIX: Test a value just above the next even Fibonacci number (144).
    If n=145, the sum should still be 188 (since 144 is included).
    """
    # Expected calculation for n=145: 2 + 8 + 34 + 144 = 188
    assert solution(145) == 188

def test_solution_n_large_value_to_check_performance_and_accuracy():
    """
    FIX: Test with a large N (e.g., 4000000, the default) to ensure the logic handles
    many iterations correctly without timing out or incorrect summation.
    This tests the core logic against the problem constraints.
    """
    # Based on Project Euler problem constraints, solution(4000000) should yield 4613732
    # (The sum of even Fibonacci numbers up to 4,000,000)
    assert solution(4000000) == 4613732

def test_solution_n_zero_edge_case():
    """
    FIX: Test the boundary condition where n=0. The loop condition (j <= 0) should immediately fail
    since j starts at 2, resulting in a total of 0.
    """
    # Expected: 0
    assert solution(0) == 0

def test_solution_n_negative_input_handling():
    """
    FIX: Test with a negative input. Since the sequence starts at 1, 2, and n is negative,
    the loop condition (j <= n) should immediately fail, returning 0.
    """
    # Expected: 0
    assert solution(-10) == 0

def test_solution_n_small_non_even_sequence():
    """
    FIX: Test a small N where only the first even term (2) is included.
    n=3 should only include 2.
    """
    # Sequence: 1, 2, 3, 5...
    # Even terms <= 3: [2]. Sum = 2.
    assert solution(3) == 2

def test_solution_n_small_non_even_sequence_boundary():
    """
    FIX: Test N=1, which is the smallest positive integer.
    The sequence starts at 1, 2. Since 2 > 1, the loop should not run, returning 0.
    (Covered by doctest, but good to explicitly test the boundary).
    """
    # Expected: 0
    assert solution(1) == 0