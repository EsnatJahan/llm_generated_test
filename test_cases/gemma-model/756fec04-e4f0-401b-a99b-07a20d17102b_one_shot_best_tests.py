import pytest
from source_module import num_digits
import math

def test_num_digits_zero():
    """Test that num_digits returns 1 for the input 0."""
    assert num_digits(0) == 1

def test_num_digits_single_digit():
    """Test num_digits for single-digit positive numbers."""
    assert num_digits(1) == 1
    assert num_digits(9) == 1

def test_num_digits_two_digits():
    """Test num_digits for two-digit positive numbers."""
    assert num_digits(10) == 2
    assert num_digits(99) == 2

def test_num_digits_three_digits():
    """Test num_digits for three-digit positive numbers."""
    assert num_digits(100) == 3
    assert num_digits(999) == 3

def test_num_digits_large_number():
    """Test num_digits for a larger number."""
    # log10(1000) = 3.0, int(3.0) + 1 = 4
    assert num_digits(1000) == 4
    # log10(99999) approx 4.999, int(4.999) + 1 = 5
    assert num_digits(99999) == 5

def test_num_digits_negative_number():
    """Test num_digits with a negative number, checking absolute value."""
    # abs(-100) is 100, which has 3 digits
    assert num_digits(-100) == 3
    # abs(-1) is 1, which has 1 digit
    assert num_digits(-1) == 1

def test_num_digits_large_negative_number():
    """Test num_digits with a large negative number."""
    # abs(-1234567) has 7 digits
    assert num_digits(-1234567) == 7