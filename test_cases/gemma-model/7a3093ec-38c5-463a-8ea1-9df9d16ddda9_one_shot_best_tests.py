import pytest
from source_module import factorial, krishnamurthy


def test_factorial_base_cases():
    """Test factorial function for base cases 0 and 1."""
    assert factorial(0) == 1
    assert factorial(1) == 1

def test_factorial_small_numbers():
    """Test factorial function for small positive integers."""
    assert factorial(2) == 2
    assert factorial(3) == 6
    assert factorial(4) == 24

def test_factorial_larger_number():
    """Test factorial function for a slightly larger number."""
    # 6! = 720
    assert factorial(6) == 720

def test_factorial_larger_number_boundary():
    """Test factorial function for a number that tests recursion depth/logic."""
    # 7! = 5040
    assert factorial(7) == 5040

def test_krishnamurthy_known_true_case():
    """Test krishnamurthy with a known Krishnamurthy Number (145)."""
    assert krishnamurthy(145) is True

def test_krishnamurthy_known_false_case():
    """Test krishnamurthy with a known non-Krishnamurthy Number (240)."""
    assert krishnamurthy(240) is False

def test_krishnamurthy_known_one_case():
    """Test krishnamurthy with the number 1."""
    assert krishnamurthy(1) is True

def test_krishnamurthy_single_digit_numbers():
    """Test krishnamurthy for single-digit numbers."""
    # 0: 0! = 1. 1 != 0. False
    assert krishnamurthy(0) is False
    # 1: 1! = 1. 1 == 1. True
    assert krishnamurthy(1) is True
    # 2: 2! = 2. 2 == 2. True
    assert krishnamurthy(2) is True
    # 3: 3! = 6. 6 != 3. False
    assert krishnamurthy(3) is False
    # 4: 4! = 24. 24 != 4. False
    assert krishnamurthy(4) is False
    # 5: 5! = 120. 120 != 5. False
    assert krishnamurthy(5) is False

def test_krishnamurthy_multiple_digit_case():
    """Test krishnamurthy for another number to ensure logic holds."""
    # Test 145 again for robustness
    assert krishnamurthy(145) is True
    # Test a number that should fail (e.g., 10: 1! + 0! = 1 + 1 = 2. 2 != 10)
    assert krishnamurthy(10) is False

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import factorial, krishnamurthy

def test_factorial_zero_edge_case():
    # FIX: Test the factorial function with the boundary case of 0, which is defined as 1.
    assert factorial(0) == 1

def test_factorial_one_edge_case():
    # FIX: Test the factorial function with the boundary case of 1, which is defined as 1.
    assert factorial(1) == 1

def test_factorial_small_number():
    # FIX: Test a small number (e.g., 2) to ensure the recursive step works correctly (2 * factorial(1) = 2 * 1 = 2).
    assert factorial(2) == 2

def test_factorial_medium_number():
    # FIX: Test a slightly larger number (e.g., 4) to ensure the recursion depth is handled correctly (4 * 3 * 2 * 1 = 24).
    assert factorial(4) == 24

def test_factorial_larger_number_boundary():
    # FIX: Test a larger number (e.g., 6) to check the recursive logic for a slightly larger input.
    # 6! = 720
    assert factorial(6) == 720

def test_factorial_large_number_boundary():
    # FIX: Test a larger number (e.g., 7) to ensure the factorial calculation scales correctly.
    # 7! = 5040
    assert factorial(7) == 5040

def test_factorial_non_positive_input_behavior():
    # FIX: Although the type hint suggests int, testing negative numbers ensures the base case logic (digit in (0, 1)) handles unexpected inputs gracefully, though the current implementation might lead to recursion depth issues for large negatives if not handled by the base case.
    # Based on the code: if digit is negative, it will recurse infinitely or crash if it doesn't hit the base case correctly. Let's test a small negative number to see the behavior.
    # For digit = -1: -1 * factorial(-2). This will likely cause RecursionError unless the logic implicitly assumes non-negative digits based on the problem context (digits 0-9).
    # Since the function is defined recursively based on digit, we test a small negative number to see if it crashes or returns an unexpected result.
    with pytest.raises(RecursionError):
        factorial(-1)

def test_krishnamurthy_known_true_case_145():
    # FIX: Re-verify the documented true case (145 = 1! + 4! + 5! = 1 + 24 + 120 = 145).
    assert krishnamurthy(145) is True

def test_krishnamurthy_known_false_case_240():
    # FIX: Re-verify the documented false case (240). 2! + 4! + 2! + 0! = 2 + 24 + 2 + 1 = 29 != 240.
    assert krishnamurthy(240) is False

def test_krishnamurthy_known_one_case_1():
    # FIX: Re-verify the documented case (1 = 1!).
    assert krishnamurthy(1) is True

def test_krishnamurthy_single_digit_match():
    # FIX: Test a single digit that is a factorial result, e.g., 6 (6! = 720, not 6). Test 1 (1! = 1).
    assert krishnamurthy(6) is False # 6! = 720 != 6
    assert krishnamurthy(1) is True # 1! = 1 == 1