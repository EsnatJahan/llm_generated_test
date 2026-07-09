import pytest
from source_module import magic_number

def test_magic_number_example_50113():
    """Tests the example case: 50113 should be a magic number."""
    # 50113 -> 5+0+1+1+3 = 10 -> 1+0 = 1. Expected: True
    assert magic_number(50113) is True

def test_magic_number_example_1234():
    """Tests the example case: 1234 should be a magic number."""
    # 1234 -> 1+2+3+4 = 10 -> 1+0 = 1. Expected: True
    assert magic_number(1234) is True

def test_magic_number_example_199():
    """Tests the example case: 199 should be a magic number."""
    # 199 -> 1+9+9 = 19 -> 1+9 = 10 -> 1+0 = 1. Expected: True
    assert magic_number(199) is True

def test_magic_number_not_magic_111():
    """Tests the example case: 111 should not be a magic number."""
    # 111 -> 1+1+1 = 3. Since 3 != 1, Expected: False
    assert magic_number(111) is False

def test_magic_number_single_digit_one():
    """Tests a single-digit number, which should immediately return False (sum is the number itself)."""
    # 1 -> sum = 1. Expected: True
    assert magic_number(1) is True

def test_magic_number_single_digit_not_one():
    """Tests a single-digit number other than 1, which should return False."""
    # 5 -> sum = 5. Expected: False
    assert magic_number(5) is False

def test_magic_number_number_sum_is_one():
    """Tests a number whose initial digit sum is 1."""
    # 100 -> 1+0+0 = 1. Expected: True
    assert magic_number(100) is True
    # 10 -> 1+0 = 1. Expected: True
    assert magic_number(10) is True

def test_magic_number_number_sum_leads_to_one():
    """Tests a number where the first sum is > 1, but the subsequent sum leads to 1."""
    # 20 -> 2+0 = 2 (Not magic)
    # 29 -> 2+9 = 11 -> 1+1 = 2 (Not magic)
    # 38 -> 3+8 = 11 -> 1+1 = 2 (Not magic)
    # 47 -> 4+7 = 11 -> 1+1 = 2 (Not magic)
    # 55 -> 5+5 = 10 -> 1+0 = 1 (Magic)
    assert magic_number(55) is True

def test_magic_number_larger_number_leading_to_one():
    """Tests a larger number that should resolve to 1."""
    # 9999 -> 9*4 = 36 -> 3+6 = 9 (Not magic)
    # 1999 -> 1+9+9+9 = 28 -> 2+8 = 10 -> 1+0 = 1 (Magic)
    assert magic_number(1999) is True

def test_magic_number_large_non_magic():
    """Tests a large number that is expected not to be a magic number."""
    # 8888 -> 8*4 = 32 -> 3+2 = 5. Expected: False
    assert magic_number(8888) is False

def test_magic_number_zero_input():
    """Tests the edge case where the input is 0."""
    # The loop condition is `while n > 0 or total_sum > 9`. If n=0 and total_sum=0 initially, the loop condition is False.
    # total_sum starts at 0. The loop is skipped. Returns total_sum == 1 (0 == 1) -> False.