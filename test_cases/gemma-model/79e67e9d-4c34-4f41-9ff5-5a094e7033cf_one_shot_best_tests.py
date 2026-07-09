import pytest
from source_module import is_power_of_two


def test_is_power_of_two_positive_powers():
    """Test cases for positive integers that are powers of two (1, 2, 4, 8, 16, ...)"""
    assert is_power_of_two(1) is True
    assert is_power_of_two(2) is True
    assert is_power_of_two(4) is True
    assert is_power_of_two(8) is True
    assert is_power_of_two(16) is True
    assert is_power_of_two(1024) is True

def test_is_power_of_two_negative_numbers():
    """Test case for negative integers, which should return False."""
    assert is_power_of_two(-1) is False
    assert is_power_of_two(-2) is False
    assert is_power_of_two(-1024) is False

def test_is_power_of_two_zero():
    """Test case for zero, which should return False based on the implementation (n > 0 check)."""
    assert is_power_of_two(0) is False

def test_is_power_of_two_non_powers():
    """Test cases for positive integers that are not powers of two."""
    assert is_power_of_two(3) is False
    assert is_power_of_two(5) is False
    assert is_power_of_two(6) is False
    assert is_power_of_two(12) is False
    assert is_power_of_two(100) is False

def test_is_power_of_two_large_number():
    """Test a larger number that is not a power of two."""
    assert is_power_of_two(1000) is False