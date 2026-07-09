import pytest
from source_module import solution


def test_solution_known_values_small_n():
    """Tests solution against known values provided in the docstring."""
    assert solution(10) == 10
    assert solution(15) == 10
    assert solution(2) == 2
    assert solution(1) == 0
    assert solution(34) == 44

def test_solution_boundary_case_n_equals_1():
    """Tests the boundary condition where n is 1, expecting 0."""
    assert solution(1) == 0

def test_solution_boundary_case_n_equals_2():
    """Tests the boundary condition where n is 2, expecting the first even Fibonacci number (2)."""
    assert solution(2) == 2

def test_solution_boundary_case_n_just_below_first_even():
    """Tests n just below the first even Fibonacci number (2), expecting 0."""
    assert solution(1) == 0

def test_solution_case_n_equals_34():
    """Tests the specific case where n is 34, expecting 44."""
    assert solution(34) == 44

def test_solution_case_n_between_terms():
    """Tests a case where n falls between Fibonacci terms, checking correct summation."""
    # Sequence: 1, 2, 3, 5, 8, 13, 21, 34, 55, 89...
    # Even terms <= 50: 2, 8, 34. Sum = 44.
    assert solution(50) == 44

def test_solution_case_n_just_above_term():
    """Tests n just above a Fibonacci term, ensuring the term is included if even."""
    # Even terms <= 55: 2, 8, 34, 55 (odd, ignored). Sum = 44.
    assert solution(55) == 44

def test_solution_case_n_large_limit():
    """Tests with a larger limit to ensure the loop handles larger numbers correctly."""
    # Fibonacci sequence up to 4,000,000.
    # The largest even Fibonacci number <= 4,000,000 is 3,535,800.
    # The sum of even Fibonacci numbers up to 4,000,000 is 1,023,341,550.
    expected_sum = 1023341550
    assert solution(4000000) == expected_sum

def test_solution_case_n_where_no_even_fibs_exist():
    """Tests a very small limit where no even Fibonacci numbers (other than 2) are included."""
    assert solution(1) == 0
    assert solution(1.5) == 0 # Although input is int, testing logic robustness if it were float, but sticking to int based on signature.
    assert solution(1.9) == 0

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_large_n_boundary():
    """
    FIX: Test a larger boundary case to ensure the loop termination and summation
    logic holds for a value significantly larger than the known test cases,
    testing the performance/correctness up to a reasonable limit.
    """
    # Fibonacci sequence: 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, ...
    # Even terms <= 1000000: 2, 8, 34, 144, 610, 2584, 10946, 46368, 196418, 832040
    # Sum up to 1000000: 2 + 8 + 34 + 144 + 610 + 2584 + 10946 + 46368 + 196418 + 832040 = 1080154
    n = 1000000
    expected_sum = 1080154
    assert solution(n) == expected_sum

def test_solution_n_just_below_next_even():
    """
    FIX: Test a case where n is just below a Fibonacci number that is even,
    ensuring that the last valid even Fibonacci number is correctly included.
    The next even Fibonacci number after 34 is 55 (odd), the next even is 89 (odd),
    the next even is 144.
    """
    # If n=143, we should sum up to 34 (sum=44).
    n = 143
    expected_sum = 44
    assert solution(n) == expected_sum

def test_solution_n_just_above_next_even():
    """
    FIX: Test a case where n is just above an even Fibonacci number,
    ensuring that the even Fibonacci number is correctly included in the sum.
    The next even Fibonacci number after 34 is 144.
    """
    # If n=144, we should sum up to 144 (sum = 44 + 144 = 188).
    n = 144
    expected_sum = 44 + 144  # 188
    assert solution(n) == expected_sum

def test_solution_large_n_with_large_even_term():
    """
    FIX: Test a case that includes a very large even Fibonacci number to ensure
    the iterative calculation handles large integers correctly and the loop terminates
    correctly when j exceeds n.
    """
    # We use a value large enough to include the 832040 term calculated above.
    n = 10000000
    # The sum up to 1000000 is 1080154. The next even term is 46368.
    # The next even term is 196418.
    # The next even term is 832040.
    # The next even term is 3524578 (which is > 10M).
    # Sum up to 10M should be 1080154 + 196418 + 832040 = 2008612
    expected_sum = 2008612
    assert solution(n) == expected_sum

def test_solution_edge_case_n_is_even_fibonacci():
    """
    FIX: Test a case where n itself is an even Fibonacci number, ensuring it is included.
    We use 34 as a known even Fibonacci number.
    """
    n = 34
    expected_sum = 44
    assert solution(n) == expected_sum