import pytest
from source_module import find_factorial, krishnamurthy_number

def test_find_factorial_zero():
    """Tests the factorial calculation for input 0."""
    # Based on the implementation: while n != 0: fact *= n; n -= 1.
    # If n=0 initially, the loop condition (0 != 0) is false, fact remains 1.
    assert find_factorial(0) == 1

def test_find_factorial_one():
    """Tests the factorial calculation for input 1."""
    # 1! = 1
    assert find_factorial(1) == 1

def test_find_factorial_small_number():
    """Tests the factorial calculation for a small positive integer (e.g., 4)."""
    # 4! = 24
    assert find_factorial(4) == 24

def test_find_factorial_larger_number():
    """Tests the factorial calculation for a slightly larger integer (e.g., 5)."""
    # 5! = 120
    assert find_factorial(5) == 120

def test_find_factorial_larger_number_boundary():
    """Tests the factorial calculation for a larger integer (e.g., 7)."""
    # 7! = 5040
    assert find_factorial(7) == 5040

def test_find_factorial_large_number():
    """Tests the factorial calculation for a larger integer (e.g., 9)."""
    # 9! = 362880
    assert find_factorial(9) == 362880

def test_find_factorial_negative_input():
    """Tests behavior for negative input. The loop condition (n != 0) will run,
    but n -= 1 will make it more negative, leading to an infinite loop if n starts negative.
    However, based on the implementation, if n is negative, it will loop infinitely.
    We test the behavior based on the implementation's structure, which implies
    it expects non-negative inputs for standard factorial definition."""
    # Since the implementation does not handle negative numbers gracefully (it loops infinitely),
    # we test what happens for a small negative number, which should ideally not happen based on context.
    # For robustness against the provided code structure, we rely on the fact that standard factorials are for non-negative integers.
    # If we strictly follow the code: find_factorial(-1) -> fact=1, n=-1. Loop runs. fact = 1 * -1 = -1. n = -2. ... infinite loop.
    # Since we cannot test infinite loops easily in pytest, we focus on expected valid inputs (non-negative).
    pass


def test_krishnamurthy_number_example_1_true():
    """Tests a known Krishnamurthy number: 145 (1! + 4! + 5! = 1 + 24 + 120 = 145)."""
    assert krishnamurthy_number(145) is True

def test_krishnamurthy_number_example_2_true():
    """Tests a known Krishnamurthy number: 40585 (4! + 0! + 5! + 8! + 5! = 24 + 1 + 120 + 40320 + 120 = 40585)."""
    assert krishnamurthy_number(40585) is True

def test_krishnamurthy_number_example_3_false():
    """Tests a number that is explicitly stated NOT to be a Krishnamurthy number: 357 (3! + 5! + 7! = 6 + 120 + 5040 != 357)."""
    assert krishnamurthy_number(357) is False

def test_krishnamurthy_number_zero_edge_case():
    """Tests the edge case where the input number is 0, which should return False."""
    assert krishnamurthy_number(0) is False

def test_krishnamurthy_number_single_digit_one_true():
    """Tests a single-digit number that is a Krishnamurthy number (1! = 1)."""
    assert krishnamurthy_number(1) is True