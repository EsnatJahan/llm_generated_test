import pytest
import math
from source_module import ceil

def test_ceil_positive_integer():
    """Test ceil function with a positive integer."""
    assert ceil(5.0) == 5

def test_ceil_positive_float_less_than_integer():
    """Test ceil function with a positive float less than its integer part."""
    assert ceil(5.1) == 6

def test_ceil_positive_float_equal_to_integer():
    """Test ceil function with a positive float exactly equal to its integer part."""
    assert ceil(5.0) == 5

def test_ceil_negative_integer():
    """Test ceil function with a negative integer."""
    assert ceil(-5.0) == -5

def test_ceil_negative_float_greater_than_integer():
    """Test ceil function with a negative float greater than its integer part (closer to zero)."""
    # ceil(-1.1) should be -1
    assert ceil(-1.1) == -1

def test_ceil_negative_float_less_than_integer():
    """Test ceil function with a negative float less than its integer part (further from zero)."""
    # ceil(-5.9) should be -5
    assert ceil(-5.9) == -5

def test_ceil_zero():
    """Test ceil function with zero."""
    assert ceil(0.0) == 0

def test_ceil_negative_zero():
    """Test ceil function with negative zero (-0.0)."""
    # Based on doctest, ceil(-0) should equal math.ceil(-0) which is 0
    assert ceil(-0.0) == 0

def test_ceil_float_just_above_integer():
    """Test ceil function with a float just above an integer."""
    assert ceil(1.0000000000000001) == 2

def test_ceil_large_positive_number():
    """Test ceil function with a large positive number."""
    large_num = 1_000_000_000
    assert ceil(large_num) == large_num

def test_ceil_large_negative_number():
    """Test ceil function with a large negative number."""
    large_num = -1_000_000_000
    assert ceil(large_num) == large_num

def test_ceil_boundary_case_from_doctest():
    """Test boundary cases derived from the doctest examples."""
    test_values = [1, -1, 0, -0, 1.1, -1.1, 1.0, -1.0, 1_000_000_000]
    for n in test_values:
        # We must handle the float conversion for the input to ceil
        if isinstance(n, float):
            assert ceil(n) == math.ceil(n)
        else:
            # For integers passed as float (e.g., 1.0, -1.0)
            assert ceil(float(n)) == math.ceil(float(n))

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import ceil

def test_ceil_large_positive_float():
    """
    FIX: Test a very large positive float to ensure the logic handles large numbers correctly,
    specifically checking the case where x - int(x) > 0.
    """
    # FIX: The previous tests might have missed very large numbers.
    assert ceil(1000000000.1) == 1000000001

def test_ceil_very_small_positive_float():
    """
    FIX: Test a very small positive float (close to zero) to ensure correct ceiling behavior.
    """
    # FIX: Test a small float like 0.00001
    assert ceil(0.00001) == 1

def test_ceil_negative_float_just_below_integer():
    """
    FIX: Test a negative float slightly less than an integer (e.g., -1.000001) to ensure it rounds up (towards zero).
    """
    # FIX: Test -1.000001. int(-1.000001) is -1. -1.000001 - (-1) = -0.000001 <= 0. Should return int(x) = -1.
    # Wait, let's re-examine the logic: return int(x) if x - int(x) <= 0 else int(x) + 1
    # x = -1.000001. int(x) = -1. x - int(x) = -1.000001 - (-1) = -0.000001. This is <= 0. Returns int(x) = -1.
    assert ceil(-1.000001) == -1

def test_ceil_negative_float_just_above_integer():
    """
    FIX: Test a negative float slightly greater than an integer (e.g., -0.999999) to ensure it rounds down (towards zero).
    """
    # FIX: Test -0.999999. int(x) = 0. x - int(x) = -0.999999 - 0 = -0.999999. This is <= 0. Returns int(x) = 0.
    assert ceil(-0.999999) == 0

def test_ceil_negative_integer():
    """
    FIX: Re-testing negative integer boundary case, ensuring it returns itself.
    """
    assert ceil(-5) == -5

def test_ceil_zero():
    """
    FIX: Re-testing zero boundary case.
    """
    assert ceil(0) == 0

def test_ceil_negative_zero():
    """
    FIX: Re-testing negative zero boundary case (which is just 0).
    """
    assert ceil(-0) == 0

def test_ceil_float_exactly_integer():
    """
    FIX: Re-testing float exactly equal to an integer, ensuring it returns the integer itself.
    """
    assert ceil(1.0) == 1
    assert ceil(-1.0) == -1
    assert ceil(1000.0) == 1000

def test_ceil_float_just_above_integer():
    """
    FIX: Test a float slightly above an integer (e.g., 1.000001) to ensure it rounds up.
    """
    # FIX: Test 1.000001. int(x) = 1. x - int(x) = 0.000001. This is > 0. Should return int(x) + 1 = 2.
    assert ceil(1.000001) == 2

def test_ceil_float_just_below_integer():
    """
    FIX: Test a float slightly below an integer (e.g., 0.999999) to ensure it rounds down.
    """
    # FIX: Test 0.999999. int(x) = 0. x - int(x) = 0.999999. This is > 0. Should return int(x