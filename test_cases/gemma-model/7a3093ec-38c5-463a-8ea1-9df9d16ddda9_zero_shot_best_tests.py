import pytest
from source_module import factorial, krishnamurthy

def test_factorial_positive_small_numbers():
    """Tests factorial calculation for small positive digits."""
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(2) == 2
    assert factorial(3) == 6

def test_factorial_positive_larger_numbers():
    """Tests factorial calculation for larger digits."""
    assert factorial(4) == 24
    assert factorial(5) == 120
    assert factorial(6) == 720

def test_factorial_edge_case_zero():
    """Tests factorial calculation for the digit 0."""
    assert factorial(0) == 1

def test_factorial_negative_input_behavior():
    """
    Tests factorial behavior for negative input.
    Based on the implementation: 1 if digit in (0, 1) else (digit * factorial(digit - 1)).
    If digit is negative, it will recurse infinitely or behave unexpectedly if not handled.
    Since the docstring only covers non-negative integers, we test based on the provided logic.
    For this specific implementation, negative input will likely cause RecursionError if not handled,
    but we test based on the defined base cases (0, 1).
    """
    with pytest.raises(RecursionError):
        factorial(-1)

def test_krishnamurthy_known_true_case():
    """Tests krishnamurthy with a known Krishnamurthy Number (145)."""
    assert krishnamurthy(145) is True

def test_krishnamurthy_known_false_case():
    """Tests krishnamurthy with a known non-Krishnamurthy Number (240)."""
    assert krishnamurthy(240) is False

def test_krishnamurthy_known_one_case():
    """Tests krishnamurthy with the number 1."""
    assert krishnamurthy(1) is True

def test_krishnamurthy_single_digit_krishnamurthy():
    """Tests single-digit numbers that are Krishnamurthy (1)."""
    assert krishnamurthy(1) is True
    assert krishnamurthy(2) is False  # 2! = 2 != 2 (Wait, 2! = 2. Let's re-check logic)
    # For number 2: duplicate=2, digit=0, fact_sum = factorial(2) = 2. 2 == 2. Should be True.
    assert krishnamurthy(2) is True
    assert krishnamurthy(3) is False # 3! = 6 != 3

def test_krishnamurthy_single_digit_non_krishnamurthy():
    """Tests single-digit numbers that are not Krishnamurthy (e.g., 3)."""
    assert krishnamurthy(3) is False
    assert krishnamurthy(4) is False # 4! = 24 != 4
    assert krishnamurthy(5) is False # 5! = 120 != 5
    assert krishnamurthy(6) is False # 6! = 720 != 6

def test_krishnamurthy_multiple_digit_non_krishnamurthy():
    """Tests a multi-digit number that is not a Krishnamurthy Number."""
    # Test 10: 1! + 0! = 1 + 1 = 2. 2 != 10.
    assert krishnamurthy(10) is False
    # Test 12: 1! + 2! = 1 + 2 = 3. 3 != 12.
    assert krishnamurthy(12) is False
    # Test 145 (known true)
    assert krishnamurthy(145) is True

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import factorial, krishnamurthy

def test_factorial_large_number():
    """
    FIX: Test factorial with a slightly larger number (e.g., 6) to ensure recursion handles it correctly,
    as the previous tests might have only covered small inputs. 6! = 720.
    """
    assert factorial(6) == 720

def test_factorial_negative_input_behavior():
    """
    FIX: The previous test passed, but the source code handles negative input by recursively calling
    factorial(digit - 1). For negative input, the current implementation will recurse infinitely
    or hit recursion limits if not handled. Since the provided source code does not explicitly
    handle negative numbers (it relies on digit in (0, 1)), we test the behavior based on the code.
    If digit is negative, it will enter the recursive branch: digit * factorial(digit - 1).
    We expect this to lead to a RecursionError for negative inputs, or we test the defined behavior
    for non-negative inputs only, as per the logic structure.
    Given the provided implementation: return 1 if digit in (0, 1) else (digit * factorial(digit - 1))
    If digit = -1, it calls -1 * factorial(-2), leading to infinite recursion or error.
    We test for the expected error if the logic is strictly followed for negative inputs.
    """
    with pytest.raises(RecursionError):
        factorial(-1)

def test_krishnamurthy_large_number_true():
    """
    FIX: Test a larger number that is known to be a Krishnamurthy number, if one exists, or a number
    constructed to test the summation logic thoroughly. Since 145 is the example, we test a number
    that requires multiple factorial calculations.
    Let's test 40585 (4! + 0! + 5! + 8! + 5!) = 24 + 1 + 120 + 40320 + 120 = 40585.
    """
    # Calculation check: 24 + 1 + 120 + 40320 + 120 = 40585
    assert krishnamurthy(40585) == True

def test_krishnamurthy_large_number_false():
    """
    FIX: Test a large number that is unlikely to be a Krishnamurthy number to ensure the
    summation logic correctly results in False. 999 should be a good test case.
    9! + 9! + 9! + 9! = 362880 * 4 = 1451520. 999 != 1451520.
    """
    assert krishnamurthy(999) == False

def test_krishnamurthy_zero_input():
    """
    FIX: Test the edge case where the input number is 0. The loop condition `while duplicate > 0`
    should immediately fail, resulting in fact_sum = 0. 0 == 0, so it should return True.
    """
    assert krishnamurthy(0) == True

def test_krishnamurthy_single_digit_non_krishnamurthy():
    """
    FIX: Test single-digit numbers that are not 0 or 1. E.g., 2. 2! = 2. Should be True.
    Test 3. 3! = 6. 6 != 3. Should be False.
    """
    assert krishnamurthy(2) == True  # 2! = 2
    assert krishnamurthy(3) == False # 3! = 6 != 3
    assert krishnamurthy(4) == False # 4! = 24 != 4

def test_krishnamurthy_multiple_digits_non_krishnamurthy():
    """
    FIX: Test a multi-digit number that is clearly not a Krishnamurthy number, like 10.
    1! + 0! = 1 + 1 = 2. 2 != 10.
    """
    assert krishnamurthy(10) == False