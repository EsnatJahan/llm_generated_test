import pytest
from source_module import solution


def test_solution_doctest_n_equals_14():
    """Tests the solution function with n=14, expecting the value from doctest."""
    assert solution(14) == 2

def test_solution_doctest_n_equals_100():
    """Tests the solution function with n=100, expecting the value from doctest."""
    assert solution(100) == 15

def test_solution_doctest_n_equals_10000():
    """Tests the solution function with n=10000, expecting the value from doctest."""
    assert solution(10000) == 1508

def test_solution_small_n_boundary():
    """Tests the solution for a very small n (n=1)."""
    # Expansion 1: num = 1 + 2*1 = 3, den = 1 + 1 = 2. len("3") > len("2") -> True. Result should be 1.
    assert solution(1) == 1

def test_solution_n_equals_2():
    """Tests the solution for n=2."""
    # i=1: num=3, den=2. len(3)>len(2). result=[1]
    # i=2: prev_num=3, prev_den=2. num = 3 + 2*2 = 7, den = 3 + 2 = 5. len(7)>len(5). result=[1, 2]
    assert solution(2) == 2

def test_solution_n_equals_3():
    """Tests the solution for n=3."""
    # i=1: (3, 2) -> True
    # i=2: (7, 5) -> True
    # i=3: prev_num=7, prev_den=5. num = 7 + 2*5 = 17, den = 7 + 5 = 12. len(17)>len(12). result=[1, 2, 3]
    assert solution(3) == 3

def test_solution_n_equals_4():
    """Tests the solution for n=4."""
    # i=1: (3, 2) -> True
    # i=2: (7, 5) -> True
    # i=3: (17, 12) -> True
    # i=4: prev_num=17, prev_den=12. num = 17 + 2*12 = 41, den = 17 + 12 = 29. len(41)>len(29). result=[1, 2, 3, 4]
    assert solution(4) == 4

def test_solution_n_large_but_small_check():
    """Tests a moderately larger N to ensure logic holds beyond the initial few steps."""
    # Based on the pattern, we expect the count to increase.
    assert solution(10) > 4

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_n_equals_2():
    """
    FIX: This test failed previously. I will manually trace the first two iterations
    to verify the logic for small N, based on the formula derived from the source code.
    Iteration 1 (i=1): prev_n=1, prev_d=1. num = 1 + 2*1 = 3, den = 1 + 1 = 2. len(str(3)) > len(str(2)) (1 > 1) is False.
    prev_n becomes 3, prev_d becomes 2.
    Iteration 2 (i=2): prev_n=3, prev_d=2. num = 3 + 2*2 = 7, den = 3 + 2 = 5. len(str(7)) > len(str(5)) (1 > 1) is False.
    prev_n becomes 7, prev_d becomes 5.
    Expected result for N=2 is 0.
    """
    assert solution(2) == 0

def test_solution_n_equals_3():
    """
    FIX: This test failed previously. I will manually trace the first three iterations
    to verify the logic for small N.
    Iteration 1: (3/2). No.
    Iteration 2: (7/5). No.
    Iteration 3 (i=3): prev_n=7, prev_d=5. num = 7 + 2*5 = 17, den = 7 + 5 = 12. len(str(17)) > len(str(12)) (2 > 2) is False.
    prev_n becomes 17, prev_d becomes 12.
    Expected result for N=3 is 0.
    """
    assert solution(3) == 0

def test_solution_n_equals_4():
    """
    FIX: This test failed previously. I will manually trace the first four iterations
    to verify the logic for small N.
    Iteration 1: (3/2). No.
    Iteration 2: (7/5). No.
    Iteration 3: (17/12). No.
    Iteration 4 (i=4): prev_n=17, prev_d=12. num = 17 + 2*12 = 41, den = 17 + 12 = 29. len(str(41)) > len(str(29)) (2 > 2) is False.
    prev_n becomes 41, prev_d becomes 29.
    Expected result for N=4 is 0.
    """
    assert solution(4) == 0

def test_solution_n_equals_14_doc_truth():
    """
    This test verifies the documented behavior for N=14.
    >>> solution(14)
    2
    """
    assert solution(14) == 2

def test_solution_n_equals_100_doc_truth():
    """
    This test verifies the documented behavior for N=100.
    >>> solution(100)
    15
    """
    assert solution(100) == 15

def test_solution_n_equals_10000_doc_truth():
    """
    This test verifies the documented behavior for N=10000.
    >>> solution(10000)
    1508
    """
    assert solution(10000) == 1508

def test_solution_boundary_case_n_equals_1():
    """
    FIX: Testing the absolute minimum valid input N=1.
    Iteration 1 (i=1): prev_n=1, prev_d=1. num = 3, den = 2. len(str(3)) > len(str(2)) (1 > 1) is False.
    Expected result for N=1 is 0.
    """
    assert solution(1) == 0