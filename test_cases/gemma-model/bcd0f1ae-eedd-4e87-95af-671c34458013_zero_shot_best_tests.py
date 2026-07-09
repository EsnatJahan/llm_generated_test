import pytest
from source_module import sum_digits, solution

def test_sum_digits_single_digit():
    """Tests sum_digits with a single digit number."""
    assert sum_digits(1) == 1

def test_sum_digits_multiple_digits():
    """Tests sum_digits with a multi-digit number."""
    assert sum_digits(12345) == 15

def test_sum_digits_large_number():
    """Tests sum_digits with a larger number."""
    assert sum_digits(999001) == 28

def test_sum_digits_zero():
    """Tests sum_digits with zero."""
    assert sum_digits(0) == 0

def test_sum_digits_large_number_with_zeros():
    """Tests sum_digits with a large number containing zeros."""
    assert sum_digits(1000000) == 1

def test_sum_digits_negative_number_behavior():
    """Tests sum_digits behavior for negative numbers (should handle based on implementation, which uses while num > 0)."""
    # Based on the implementation (while num > 0), negative numbers will return 0.
    assert sum_digits(-123) == 0

def test_solution_base_case_n_9():
    """Tests solution for max_n = 9, expecting the known correct value 13."""
    assert solution(9) == 13

def test_solution_base_case_n_10():
    """Tests solution for max_n = 10, expecting the known correct value 17."""
    assert solution(10) == 17

def test_solution_intermediate_case_n_50():
    """Tests solution for max_n = 50, expecting the known correct value 91."""
    assert solution(50) == 91

def test_solution_boundary_case_n_1():
    """Tests solution for the smallest meaningful input, max_n = 1."""
    # The loop starts at i=2, so for max_n=1, the loop doesn't run.
    # Initial state: pre_numerator=1, cur_numerator=2. Returns sum_digits(2) = 2.
    assert solution(1) == 2

def test_solution_boundary_case_n_2():
    """Tests solution for max_n = 2."""
    # i=2: e_cont = 2*2//3 = 1. pre_numerator=2, cur_numerator = 1*2 + 1 = 3.
    # Returns sum_digits(3) = 3.
    assert solution(2) == 3

def test_solution_case_n_3():
    """Tests solution for max_n = 3."""
    # i=2: cur_numerator = 3 (as above)
    # i=3: e_cont = 2*3//3 = 2. pre_numerator=3, cur_numerator = 2*3 + 2 = 8.
    # Returns sum_digits(8) = 8.
    assert solution(3) == 8

def test_solution_case_n_4():
    """Tests solution for max_n = 4."""
    # i=2: cur_numerator = 3
    # i=3: cur_numerator = 8
    # i=4: e_cont = 1. pre_numerator=8, cur_numerator = 1*8 + 3 = 11.
    # Returns sum_digits(11) = 2.
    assert solution(4) == 2