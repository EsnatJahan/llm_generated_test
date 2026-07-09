import pytest
from source_module import single_number

def test_single_number_basic_case():
    """Test finding the single number in a simple list."""
    nums = [1, 2, 1]
    # 1 ^ 2 ^ 1 = (1 ^ 1) ^ 2 = 0 ^ 2 = 2
    assert single_number(nums) == 2

def test_single_number_single_element():
    """Test case with a list containing only one element."""
    nums = [5]
    # 5 ^ 0 = 5
    assert single_number(nums) == 5

def test_single_number_larger_numbers():
    """Test with a list containing larger integers."""
    nums = [10, 5, 10, 5, 3]
    # 10 ^ 5 ^ 10 ^ 5 ^ 3 = (10 ^ 10) ^ (5 ^ 5) ^ 3 = 0 ^ 0 ^ 3 = 3
    assert single_number(nums) == 3

def test_single_number_negative_numbers():
    """Test with a list containing negative integers."""
    nums = [-1, 2, -1]
    # -1 ^ 2 ^ -1 = (-1 ^ -1) ^ 2 = 0 ^ 2 = 2
    assert single_number(nums) == 2

def test_single_number_zero_as_single():
    """Test when zero is the single number."""
    nums = [5, 5, 0]
    # 5 ^ 5 ^ 0 = 0 ^ 0 = 0
    assert single_number(nums) == 0

def test_single_number_zero_is_paired():
    """Test when zero appears an even number of times (should return 0 if all others are paired)."""
    nums = [1, 1, 0, 0]
    # 1 ^ 1 ^ 0 ^ 0 = 0
    assert single_number(nums) == 0

def test_single_number_all_paired_returns_zero():
    """Test case where all numbers appear twice (should return 0 as per docstring)."""
    nums = [4, 4, 1, 1, 2, 2]
    # 4^4^1^1^2^2 = 0
    assert single_number(nums) == 0

def test_single_number_large_set():
    """Test with a larger set of numbers."""
    nums = [100, 200, 100, 300, 200]
    # 100^200^100^300^200 = (100^100) ^ (200^200) ^ 300 = 0 ^ 0 ^ 300 = 300
    assert single_number(nums) == 300