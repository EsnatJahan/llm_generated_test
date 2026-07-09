import pytest
from source_module import find_factorial, krishnamurthy_number

def test_find_factorial_zero():
    """Test find_factorial with input 0, expecting 1 (based on implementation logic)"""
    # Tracing find_factorial(0):
    # fact = 1
    # while 0 != 0: (False) -> loop does not run
    # return fact (1)
    assert find_factorial(0) == 1

def test_find_factorial_one():
    """Test find_factorial with input 1, expecting 1"""
    # Tracing find_factorial(1):
    # fact = 1
    # while 1 != 0:
    #   fact = 1 * 1 = 1
    #   n = 0
    # return fact (1)
    assert find_factorial(1) == 1

def test_find_factorial_five():
    """Test find_factorial with input 5, expecting 120 (5!)"""
    # Tracing find_factorial(5):
    # fact = 1
    # n=5: fact = 1*5 = 5, n=4
    # n=4: fact = 5*4 = 20, n=3
    # n=3: fact = 20*3 = 60, n=2
    # n=2: fact = 60*2 = 120, n=1
    # n=1: fact = 120*1 = 120, n=0
    # return fact (120)
    assert find_factorial(5) == 120

def test_find_factorial_zero_digit():
    """Test find_factorial with input 0, expecting 1 (0! = 1)"""
    # Tracing find_factorial(0): returns 1
    assert find_factorial(0) == 1

def test_find_factorial_larger_number():
    """Test find_factorial with a larger number, e.g., 4 (4! = 24)"""
    # 4! = 24
    assert find_factorial(4) == 24

def test_krishnamurthy_number_example_145():
    """Test krishnamurthy_number with the known example 145 (1! + 4! + 5! = 1 + 24 + 120 = 145)"""
    # Tracing krishnamurthy_number(145):
    # temp=145. sum_of_digits = 0
    # 1. temp=145. digit=5. sum_of_digits += find_factorial(5) = 120. temp=14.
    # 2. temp=14. digit=4. sum_of_digits += find_factorial(4) = 24. sum_of_digits = 144. temp=1.
    # 3. temp=1. digit=1. sum_of_digits += find_factorial(1) = 1. sum_of_digits = 145. temp=0.
    # return 145 == 145 (True)
    assert krishnamurthy_number(145) is True

def test_krishnamurthy_number_example_40585():
    """Test krishnamurthy_number with the known example 40585 (4! + 0! + 5! + 8! + 5! = 24 + 1 + 120 + 40320 + 120 = 40585)"""
    # 4! = 24, 0! = 1, 5! = 120, 8! = 40320, 5! = 120
    # Sum = 24 + 1 + 120 + 40320 + 120 = 40585
    assert krishnamurthy_number(40585) is True

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import find_factorial, krishnamurthy_number

def test_krishnamurthy_number_zero():
    """
    Test case for the edge case where the input number is 0.
    The function is documented to return False for n=0.
    """
    assert krishnamurthy_number(0) is False

def test_krishnamurthy_number_not_krishnamurthy():
    """
    Test case for a number that is explicitly stated NOT to be a Krishnamurthy number (e.g., 357).
    This ensures the comparison logic (sum_of_digits == n) works correctly when they are unequal.
    """
    # 3! + 5! + 7! = 6 + 120 + 5040 = 5166 != 357
    assert krishnamurthy_number(357) is False

def test_krishnamurthy_number_single_digit_match():
    """
    Test case for a single-digit number that is a factorial of itself (e.g., 1! = 1).
    This tests the loop structure when only one digit is processed.
    """
    # 1! = 1. 1 == 1. Should be True.
    assert krishnamurthy_number(1) is True

def test_krishnamurthy_number_single_digit_mismatch():
    """
    Test case for a single-digit number that is not a factorial of itself (e.g., 2).
    2! = 2. 2 == 2. Should be True. (Wait, 2! = 2, so this should be True)
    Let's test 2: 2! = 2. 2 == 2.
    Let's test 3: 3! = 6. 6 != 3. Should be False.
    """
    # 3! = 6. 6 != 3.
    assert krishnamurthy_number(3) is False

def test_krishnamurthy_number_large_number_not_match():
    """
    Test case for a larger number that is unlikely to match, ensuring the summation logic is sound.
    """
    # Test a number where the sum is clearly not equal to the number.
    # 10! is huge, but the sum of factorials of digits is small.
    # 9! = 362880. Digits of 9! are 3, 6, 2, 8, 8, 0.
    # 3! + 6! + 2! + 8! + 8! + 0! = 6 + 720 + 2 + 40320 + 40320 + 1 = 81469
    assert krishnamurthy_number(362880) is False

@patch('source_module.find_factorial')
def test_krishnamurthy_number_example_145_mocked(mock_find_factorial):
    """
    FIX: Although the previous test passed, I am explicitly mocking find_factorial to ensure
    the krishnamurthy_number logic correctly aggregates the results from find_factorial.
    This covers the path where find_factorial is called multiple times.
    """
    # Setup mock behavior for digits 1, 4, 5
    # find_factorial(1) -> 1! = 1
    # find_factorial(4) -> 4! = 24
    # find_factorial(5) -> 5! = 120
    mock_find_factorial.side_effect = lambda n: {1: 1, 4: 24, 5: 120}.get(n, 1) # Defaulting to 1 for safety, though inputs should be 0-9

    # Expected sum: 1 + 24 + 120 = 145
    assert krishnamurthy_number(145) is True
    # Verify find_factorial was called for digits 5, 4, 1 in sequence (order depends on implementation)
    # Since the implementation processes digits from right to left (145 -> 5, 4, 1), we check calls for 5,