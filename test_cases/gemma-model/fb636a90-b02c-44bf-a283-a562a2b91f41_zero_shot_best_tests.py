import pytest
from source_module import different_signs

def test_different_signs_positive_and_negative():
    """Test case where one number is positive and the other is negative."""
    assert different_signs(1, -1) is True

def test_different_signs_positive_and_positive():
    """Test case where both numbers are positive (should return False)."""
    assert different_signs(1, 1) is False

def test_different_signs_large_numbers_opposite_signs():
    """Test case with very large numbers having opposite signs."""
    num1 = 1000000000000000000000000000
    num2 = -1000000000000000000000000000
    assert different_signs(num1, num2) is True

def test_different_signs_large_numbers_opposite_signs_reversed():
    """Test case with very large numbers having opposite signs in reverse order."""
    num1 = -1000000000000000000000000000
    num2 = 1000000000000000000000000000
    assert different_signs(num1, num2) is True

def test_different_signs_positive_and_positive_small():
    """Test case with small positive numbers (should return False)."""
    assert different_signs(50, 278) is False

def test_different_signs_zero_and_positive():
    """Test case where one number is zero and the other is positive (should return False)."""
    assert different_signs(0, 2) is False

def test_different_signs_positive_and_zero():
    """Test case where one number is positive and the other is zero (should return False)."""
    assert different_signs(2, 0) is False

def test_different_signs_zero_and_zero():
    """Test case where both numbers are zero (should return False)."""
    # 0 ^ 0 = 0, which is not < 0
    assert different_signs(0, 0) is False

def test_different_signs_negative_and_negative():
    """Test case where both numbers are negative (should return False)."""
    num1 = -5
    num2 = -10
    # -5 ^ -10 = 5 (or -5 ^ -10 = 5 in 2's complement context, but the result of XOR is checked against < 0)
    # In Python, XOR on negative numbers works based on their bit representation.
    # -5 (e.g., ...11111011) ^ -10 (e.g., ...11110110) results in a negative number if the sign bit is set differently.
    # Let's rely on the logic: opposite signs means one is negative and one is non-negative (or zero).
    # If both are negative, they should return False.
    assert different_signs(num1, num2) is False

def test_different_signs_negative_and_positive():
    """Test case where one number is negative and the other is positive (should return True)."""
    num1 = -5
    num2 = 10
    assert different_signs(num1, num2) is True