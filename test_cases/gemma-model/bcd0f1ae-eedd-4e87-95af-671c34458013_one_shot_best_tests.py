import pytest
from source_module import sum_digits, solution

def test_sum_digits_single_digit():
    """Tests sum_digits with a single-digit number."""
    assert sum_digits(1) == 1

def test_sum_digits_multi_digit_number():
    """Tests sum_digits with a multi-digit number."""
    assert sum_digits(12345) == 15

def test_sum_digits_large_number():
    """Tests sum_digits with a larger number."""
    assert sum_digits(999001) == 28

def test_sum_digits_zero():
    """Tests sum_digits with zero."""
    assert sum_digits(0) == 0

def test_sum_digits_large_number_with_zeros():
    """Tests sum_digits with a number containing zeros."""
    assert sum_digits(10203) == 6

def test_sum_digits_negative_number_behavior():
    """
    Tests sum_digits with a negative number.
    Based on the implementation (while num > 0), it should behave based on the absolute value
    if the input is negative, as the loop condition will immediately fail if num starts negative.
    However, the type hint suggests int, and the logic implies positive integers.
    We test based on the loop condition.
    """
    # Since the loop condition is `while num > 0`, negative numbers will result in 0.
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
    """Tests solution for the smallest valid input, max_n = 1."""
    # The loop range is range(2, 1 + 1) which is range(2, 2), so the loop doesn't run.
    # Initial state: cur_numerator = 2. sum_digits(2) = 2.
    assert solution(1) == 2

def test_solution_boundary_case_n_2():
    """Tests solution for max_n = 2."""
    # i=2: temp=1, e_cont=2*2//3 = 1. pre_numerator=2, cur_numerator=1*2 + 1 = 3.
    # Returns sum_digits(3) = 3.
    assert solution(2) == 3

def test_solution_case_n_3():
    """Tests solution for max_n = 3."""
    # i=2: cur_numerator = 3
    # i=3: temp=3, e_cont=2*3//3 = 2. pre_numerator=3, cur_numerator=2*3 + 3 = 9.
    # Returns sum_digits(9) = 9.
    assert solution(3) == 9

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import sum_digits, solution

def test_sum_digits_positive_small_number():
    """Test sum_digits with a single-digit positive number, based on doctest."""
    assert sum_digits(1) == 1

def test_sum_digits_positive_multi_digit_number():
    """Test sum_digits with a multi-digit positive number, based on doctest."""
    assert sum_digits(12345) == 15

def test_sum_digits_large_number():
    """Test sum_digits with a larger positive number."""
    assert sum_digits(999001) == 28

def test_sum_digits_zero():
    """Test sum_digits with zero, an edge case."""
    assert sum_digits(0) == 0

def test_sum_digits_large_number_with_zeros():
    """Test sum_digits with a large number containing zeros."""
    assert sum_digits(1000000) == 1

def test_sum_digits_negative_number_behavior():
    """Test sum_digits with a negative number. Based on implementation, it should handle the absolute value implicitly if num > 0 check is strict, but the current implementation handles positive numbers via while num > 0. We test behavior for negative input."""
    # The implementation uses while num > 0, so for negative numbers, it returns 0.
    assert sum_digits(-123) == 0

def test_sum_digits_large_number_with_trailing_zeros():
    """Test sum_digits with a number ending in zeros."""
    assert sum_digits(1200) == 3

def test_sum_digits_large_number_with_all_nines():
    """Test sum_digits with a number composed entirely of nines."""
    assert sum_digits(9999) == 36

def test_sum_digits_large_number_with_mixed_digits():
    """Test sum_digits with a complex positive number."""
    assert sum_digits(123456789) == 45

def test_solution_base_case_n_9():
    """Test solution with max_n=9, based on doctest."""
    assert solution(9) == 13

def test_solution_base_case_n_10():
    """Test solution with max_n=10, based on doctest."""
    assert solution(10) == 17

def test_solution_base_case_n_50():
    """Test solution with max_n=50, based on doctest."""
    assert solution(50) == 91

def test_solution_max_n_1():
    """Test solution for the smallest non-trivial case, max_n=1."""
    # n_0=1, n_1=2. The loop starts at i=2. If max_n=1, the loop doesn't run.
    # The function returns sum_digits(cur_numerator) which is sum_digits(2).
    assert solution(1) == 2

def test_solution_max_n_2():
    """Test solution for max_n=2."""
    # i=2: e_cont = 2*2//3 = 1. pre_numerator=1, cur_numerator=2.
    # pre_numerator = 2
    # cur_numerator = 1 * 2 + 1 = 3
    # Returns sum_digits(3) = 3
    assert solution(2) == 3

def test_solution_max_n_3():
    """Test solution for max_n=3."""
    # i=2: pre=2, cur=3
    # i=3: e_cont = 2*3//3 = 2. pre=3, cur = 2 * 3 + 2 = 8
    # Returns sum_digits(8) = 8
    assert solution(3) == 8

def test_solution_max_n_4():
    """Test solution for max_n=4."""
    # i=2: pre=2, cur=3
    # i=3: pre=3, cur=8
    # i=4: e_cont = 2*4//3 = 2. pre=8, cur = 2 * 8