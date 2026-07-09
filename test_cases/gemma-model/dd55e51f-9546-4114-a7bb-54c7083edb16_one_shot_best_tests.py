import pytest
from source_module import magic_number

def test_magic_number_example_50113():
    """Tests the example case 50113 which should be a magic number."""
    # 50113 -> 5+0+1+1+3 = 10 -> 1+0 = 1. Expected: True
    assert magic_number(50113) is True

def test_magic_number_example_1234():
    """Tests the example case 1234 which should be a magic number."""
    # 1234 -> 1+2+3+4 = 10 -> 1+0 = 1. Expected: True
    assert magic_number(1234) is True

def test_magic_number_example_199():
    """Tests the example case 199 which should be a magic number."""
    # 199 -> 1+9+9 = 19 -> 1+9 = 10 -> 1+0 = 1. Expected: True
    assert magic_number(199) is True

def test_magic_number_not_magic_111():
    """Tests the example case 111 which should NOT be a magic number."""
    # 111 -> 1+1+1 = 3. Since 3 != 1, Expected: False
    assert magic_number(111) is False

def test_magic_number_single_digit_one():
    """Tests a single-digit number, which should result in False (sum != 1)."""
    # 1 -> sum = 1. Wait, the logic seems to handle this.
    # n=1. Loop starts. total_sum=0.
    # Iter 1: n=1. total_sum += 1%10 (1). n //= 10 (0). total_sum=1.
    # Loop condition: n>0 (False) or total_sum>9 (False). Loop terminates.
    # Returns total_sum == 1 (1 == 1) -> True.
    assert magic_number(1) is True

def test_magic_number_single_digit_nine():
    """Tests a single-digit number 9, which should result in False."""
    # n=9.
    # Iter 1: n=9. total_sum += 9%10 (9). n //= 10 (0). total_sum=9.
    # Loop condition: n>0 (False) or total_sum>9 (False). Loop terminates.
    # Returns total_sum == 1 (9 == 1) -> False.
    assert magic_number(9) is False

def test_magic_number_number_sum_to_one_immediately():
    """Tests a number whose digit sum is 1 (e.g., 10, 100)."""
    # 10 -> 1+0 = 1. Expected: True
    assert magic_number(10) is True
    # 100 -> 1+0+0 = 1. Expected: True
    assert magic_number(100) is True

def test_magic_number_number_sum_to_not_one():
    """Tests a number whose digit sum is not 1 (e.g., 2, 11)."""
    # 2 -> sum = 2. Expected: False
    assert magic_number(2) is False
    # 11 -> 1+1 = 2. Expected: False
    assert magic_number(11) is False

def test_magic_number_larger_number_complex_path():
    """Tests a larger number to ensure the recursive summing logic works correctly."""
    # Test 493193 (Example from similar problems, testing complex path)
    # 493193 -> 4+9+3+1+9+3 = 29
    # 29 -> 2+9 = 11
    # 11 -> 1+1 = 2. Expected: False
    assert magic_number(493193) is False

def test_magic_number_large_number_magic():
    """Tests a larger number that is expected to be a magic number."""
    # Test 888888888888888