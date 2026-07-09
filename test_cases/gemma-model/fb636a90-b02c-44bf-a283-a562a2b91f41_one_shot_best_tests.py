import pytest
from source_module import different_signs

def test_different_signs_opposite_positive_negative():
    """Test case where one number is positive and the other is negative."""
    assert different_signs(1, -1) == True

def test_different_signs_opposite_negative_positive():
    """Test case where one number is negative and the other is positive."""
    assert different_signs(-1000000000000000000000000000, 1000000000000000000000000000) == True

def test_different_signs_positive_positive():
    """Test case where both numbers are positive (should return False)."""
    assert different_signs(1, 1) == False

def test_different_signs_negative_negative():
    """Test case where both numbers are negative (should return False)."""
    assert different_signs(-1, -1) == False

def test_different_signs_positive_and_positive_different_values():
    """Test case where both numbers are positive but different (should return False)."""
    assert different_signs(50, 278) == False

def test_different_signs_zero_and_positive():
    """Test case where one number is zero and the other is positive (should return False)."""
    assert different_signs(0, 2) == False

def test_different_signs_positive_and_zero():
    """Test case where one number is positive and the other is zero (should return False)."""
    assert different_signs(2, 0) == False

def test_different_signs_zero_and_zero():
    """Test case where both numbers are zero (should return False)."""
    assert different_signs(0, 0) == False

def test_different_signs_large_numbers_opposite_signs():
    """Test case using very large numbers with opposite signs (should return True)."""
    num1 = 1000000000000000000000000000
    num2 = -1000000000000000000000000000
    assert different_signs(num1, num2) == True

def test_different_signs_large_numbers_same_sign():
    """Test case using very large numbers with the same sign (should return False)."""
    num1 = 1000000000000000000000000000
    num2 = 1000000000000000000000000000
    assert different_signs(num1, num2) == False