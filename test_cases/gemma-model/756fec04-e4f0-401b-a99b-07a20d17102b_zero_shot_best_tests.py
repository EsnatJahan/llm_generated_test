import pytest
from source_module import num_digits
import math

def test_num_digits_positive_number():
    """Test num_digits with a positive integer."""
    # 100 has 3 digits (1, 0, 0)
    assert num_digits(100) == 3

def test_num_digits_single_digit_positive():
    """Test num_digits with a single-digit positive integer."""
    # 7 has 1 digit
    assert num_digits(7) == 1

def test_num_digits_large_number():
    """Test num_digits with a large number."""
    # 123456 has 6 digits
    assert num_digits(123456) == 6

def test_num_digits_number_just_below_power_of_ten():
    """Test num_digits for a number just below a power of ten (e.g., 999)."""
    # 999 has 3 digits
    assert num_digits(999) == 3

def test_num_digits_power_of_ten():
    """Test num_digits for a power of ten (e.g., 1000)."""
    # 1000 has 4 digits
    assert num_digits(1000) == 4

def test_num_digits_zero_edge_case():
    """Test num_digits with zero, which should return 1."""
    # Based on the code: if n==0: return 1
    assert num_digits(0) == 1

def test_num_digits_negative_number():
    """Test num_digits with a negative number, checking absolute value."""
    # -123 has 3 digits (absolute value is 123)
    assert num_digits(-123) == 3

def test_num_digits_large_negative_number():
    """Test num_digits with a large negative number."""
    # -987654321 has 9 digits
    assert num_digits(-987654321) == 9