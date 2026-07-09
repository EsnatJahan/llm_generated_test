import pytest
from source_module import is_power_of_two

def test_is_power_of_two_positive_powers():
    """Test cases for positive integers that are powers of two (1, 2, 4, 8, 16, etc.)."""
    assert is_power_of_two(1) is True
    assert is_power_of_two(2) is True
    assert is_power_of_two(4) is True
    assert is_power_of_two(8) is True
    assert is_power_of_two(16) is True
    assert is_power_of_two(1024) is True

def test_is_power_of_two_negative_numbers():
    """Test cases for negative integers, which should not be powers of two."""
    assert is_power_of_two(-1) is False
    assert is_power_of_two(-2) is False
    assert is_power_of_two(-1024) is False

def test_is_power_of_two_zero():
    """Test case for zero, which should not be a power of two (n > 0 condition)."""
    assert is_power_of_two(0) is False

def test_is_power_of_two_non_powers_of_two_positive():
    """Test cases for positive integers that are not powers of two."""
    assert is_power_of_two(3) is False
    assert is_power_of_two(5) is False
    assert is_power_of_two(6) is False
    assert is_power_of_two(12) is False
    assert is_power_of_two(1023) is False

def test_is_power_of_two_large_numbers():
    """Test cases for larger numbers, including non-powers of two."""
    # 1024 is 2^10 (power of two)
    assert is_power_of_two(1024) is True
    # 1025 is not a power of two
    assert is_power_of_two(1025) is False
    # A large non-power of two
    assert is_power_of_two(4096 + 1) is False