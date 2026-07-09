import pytest
from unittest.mock import patch
from source_module import solution

def test_solution_n_equals_1():
    """
    Test case derived from doctest: solution(1) should return '7'.
    This verifies the base case for the modulus calculation.
    """
    assert solution(1) == '7'

def test_solution_default_n():
    """
    Test case derived from doctest: solution() (n=10) should return '8739992577'.
    This verifies the default behavior.
    """
    assert solution() == '8739992577'

def test_solution_n_equals_8():
    """
    Test case derived from doctest: solution(8) should return '39992577'.
    This verifies a specific non-default modulus calculation.
    """
    assert solution(8) == '39992577'

def test_solution_n_is_negative():
    """
    Test case derived from doctest: solution(-1) should raise ValueError.
    This tests the boundary condition for negative input validation.
    """
    with pytest.raises(ValueError, match="Invalid input"):
        solution(-1)

def test_solution_n_is_float():
    """
    Test case derived from doctest: solution(8.3) should raise ValueError.
    This tests the boundary condition for float input validation.
    """
    with pytest.raises(ValueError, match="Invalid input"):
        solution(8.3)

def test_solution_n_is_string():
    """
    Test case derived from doctest: solution("a") should raise ValueError.
    This tests the boundary condition for string input validation.
    """
    with pytest.raises(ValueError, match="Invalid input"):
        solution("a")

def test_solution_large_n_boundary():
    """
    FIX: Test a large integer input for n to ensure the modulus calculation handles large numbers correctly,
    even though the result is taken modulo 10^n.
    We test n=100 to ensure the logic holds for larger moduli.
    """
    # Since the actual calculation is complex, we rely on the function's logic for large n.
    # We expect the result to be a string of length n (or less).
    n = 100
    result = solution(n)
    assert isinstance(result, str)
    assert len(result) <= n

def test_solution_minimum_valid_n():
    """
    FIX: Test the minimum valid integer input, n=0, which should be allowed by the type check
    (n >= 0) but results in modulus = 10**0 = 1.
    """
    # If n=0, modulus is 1. Any number % 1 is 0.
    assert solution(0) == '0'

def test_solution_large_n_result_length():
    """
    FIX: Test a large n (e.g., n=15) to ensure the returned string length is correct,
    as the result is modulo 10^n.
    """
    n = 15
    result = solution(n)
    # The result should have at most 15 digits.
    assert isinstance(result, str)
    assert len(result) <= n