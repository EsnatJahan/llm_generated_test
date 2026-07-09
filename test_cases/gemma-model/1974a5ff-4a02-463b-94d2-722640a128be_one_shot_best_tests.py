import pytest
from source_module import num_perfect_squares
import math

def test_num_perfect_squares_perfect_square():
    """Test case where the number is a perfect square (should return 1)."""
    assert num_perfect_squares(9) == 1
    assert num_perfect_squares(16) == 1
    assert num_perfect_squares(1) == 1
    assert num_perfect_squares(100) == 1

def test_num_perfect_squares_two_squares():
    """Test cases where the number can be expressed as the sum of two squares (should return 2)."""
    # Example: 10 = 3^2 + 1^2
    assert num_perfect_squares(10) == 2
    # Example: 25 = 5^2 + 0^2 (The logic checks for i >= 1, but if number-i^2 is a perfect square, it returns 2)
    # Let's check 25: sqrt(25)=5. i=3: 25-9=16, sqrt(16)=4. 4^2=16. Returns 2. (5^2 + 4^2)
    assert num_perfect_squares(25) == 2
    # Example: 50 = 7^2 + 1^2 (49+1)
    assert num_perfect_squares(50) == 2
    # Example: 50 = 5^2 + 5^2 (25+25) - This case is covered by the loop checking if number - i^2 is a perfect square.
    # For 50: i=5, 50-25=25, sqrt(25)=5. Returns 2.
    assert num_perfect_squares(50) == 2

def test_num_perfect_squares_three_squares():
    """Test cases where the number requires three squares (should return 3)."""
    # Example: 12 = 2^2 + 2^2 + 2^2
    assert num_perfect_squares(12) == 3
    # Test a number that is not 1 or 2 squares, and not of the form 4^a(8b+7)
    # 7: 7 = 4^0(8*0 + 7). Should return 4 based on the theorem check.
    assert num_perfect_squares(7) == 4
    # 31 = 5^2 + 2^2 + 1^2 + 1^2 (Wait, 31 is 4 squares according to example, let's trace the code)
    # 31 is not a square. 31 % 4 != 0. 31 % 8 = 7. Should return 4.
    assert num_perfect_squares(31) == 4
    # 29: Not square. 29 % 4 != 0. 29 % 8 = 5. Not 7.
    # Check 2 squares: i=1, 29-1=28 (not sq). i=2, 29-4=25 (sq, 5^2). Returns 2. (2^2 + 5^2)
    assert num_perfect_squares(29) == 2

    # Test a number that should fall through to 3 squares
    # 18: Not square. 18 % 4 != 0. 18 % 8 = 2. Not 7.
    # Check 2 squares: i=1, 17 (no). i=2, 14 (no). i=3, 9 (sq, 3^2). Returns 2. (3^2 + 3^2)
    assert num_perfect_squares(18) == 2

    # Let's find a number that requires 3 squares.
    # 11: Not square. 11 % 4 != 0. 11 % 8 = 3. Not 7.
    # Check 2 squares: i=1, 10 (no). i=2, 7 (no). i=3, 2 (no). Returns 3. (e.g., 3^2 + 1^2 + 1^2)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import num_perfect_squares
import math

def test_num_perfect_squares_perfect_square():
    """Test case for when the number is a perfect square (should return 1)."""
    # FIX: This test was passing, but ensuring the logic for perfect squares is robust.
    assert num_perfect_squares(9) == 1
    assert num_perfect_squares(16) == 1
    assert num_perfect_squares(1) == 1

def test_num_perfect_squares_two_squares_case_1():
    """Test case for a number that is a sum of two squares (e.g., 10 = 3^2 + 1^2)."""
    # FIX: This addresses the failure in the previous suite. 10 should return 2.
    assert num_perfect_squares(10) == 2
    assert num_perfect_squares(5) == 2  # 2^2 + 1^2
    assert num_perfect_squares(25) == 1 # Edge case: 25 is a perfect square, should be 1, though the code handles this first. Let's test a non-square sum of 2.
    assert num_perfect_squares(20) == 2 # 4^2 + 2^2

def test_num_perfect_squares_two_squares_case_2():
    """Test case for a number that is NOT a sum of two squares, forcing it to 3 squares."""
    # FIX: This test specifically targets the scenario where the loop for 2 squares fails,
    # and the function should correctly fall through to return 3.
    # Example: 12 = 2^2 + 2^2 + 2^2 (3 squares). 12 is not sum of 2 squares (max square < 12 is 3^2=9, 12-9=3, not square. 2^2=4, 12-4=8, not square).
    assert num_perfect_squares(12) == 3
    assert num_perfect_squares(7) == 4 # 7 = 4^0(8*0 + 7), should return 4 based on Legendre's theorem check.

def test_num_perfect_squares_three_squares_case_1():
    """Test case for a number that requires exactly 3 squares (e.g., 3 = 1^2 + 1^2 + 1^2)."""
    # FIX: This ensures the final return 3 path is hit correctly when 1 and 2 square checks fail.
    assert num_perfect_squares(3) == 3
    assert num_perfect_squares(6) == 3 # 2^2 + 1^2 + 1^2

def test_num_perfect_squares_four_squares_case_1():
    """Test case for a number that requires exactly 4 squares (e.g., 31 = 5^2 + 2^2 + 1^2 + 1^2)."""
    # FIX: This tests the condition where the number is of the form 8b + 7 after dividing by 4^a.
    assert num_perfect_squares(31) == 4
    assert num_perfect_squares(7) == 4 # 7 is 8*0 + 7

def test_num_perfect_squares_four_squares_case_2():
    """Test case for a number that requires 4 squares, involving powers of 4."""
    # FIX: Test a number like 68. 68 = 4^1 * 17. 17 = 8*2 + 1. So it should be 3 squares.
    # Let's test a number that results in 8b+7 after division by 4^a.
    # If number = 7, it returns 4.
    # If number = 28. 28 = 4^1 * 7. 7 % 8 == 7. Should return 4.
    assert num_perfect_squares(28) == 4

def test_num_perfect_squares_boundary_case_large_number():
    """Test a larger number that should resolve to 3 squares."""
    # FIX: Test a larger number to ensure the loop for 2 squares doesn't miss anything.
    # 50 =