import pytest
from source_module import single_number

def test_single_number_basic_case():
    """Test case with a standard array where one number appears once."""
    nums = [1, 2, 1]
    # 1 ^ 2 ^ 1 = (1 ^ 1) ^ 2 = 0 ^ 2 = 2
    assert single_number(nums) == 2

def test_single_number_single_element():
    """Test case with a list containing only one element."""
    nums = [5]
    # 5 ^ 0 (initial i) = 5
    assert single_number(nums) == 5

def test_single_number_larger_numbers():
    """Test case with larger integers."""
    nums = [10, 20, 10, 20, 30]
    # 10 ^ 20 ^ 10 ^ 20 ^ 30 = (10^10) ^ (20^20) ^ 30 = 0 ^ 0 ^ 30 = 30
    assert single_number(nums) == 30

def test_single_number_negative_numbers():
    """Test case involving negative integers."""
    nums = [-1, 2, -1, 2, 5]
    # -1 ^ 2 ^ -1 ^ 2 ^ 5 = (-1 ^ -1) ^ (2 ^ 2) ^ 5 = 0 ^ 0 ^ 5 = 5
    assert single_number(nums) == 5

def test_single_number_all_pairs_return_zero():
    """Test case where all numbers appear exactly twice (should return 0 based on docstring implication)."""
    nums = [4, 4, 1, 1, 2, 2]
    # 4^4^1^1^2^2 = 0
    assert single_number(nums) == 0

def test_single_number_empty_list():
    """Test case with an empty list. The loop won't run, initial i=0 is returned."""
    nums = []
    assert single_number(nums) == 0

def test_single_number_odd_occurrence_of_three():
    """Test case where one number appears three times (odd occurrence)."""
    nums = [7, 3, 7, 3, 7]
    # 7 ^ 3 ^ 7 ^ 3 ^ 7 = (7^7) ^ (3^3) ^ 7 = 0 ^ 0 ^ 7 = 7
    assert single_number(nums) == 7

def test_single_number_complex_combination():
    """Test case with a mix of positive, negative, and zero."""
    nums = [0, 5, -5, 10, 10]
    # 0 ^ 5 ^ -5 ^ 10 ^ 10 = 0 ^ (5 ^ -5) ^ (10 ^ 10) = 0 ^ 0 ^ 0 = 0
    assert single_number(nums) == 0

def test_single_number_single_negative():
    """Test case where the single number is negative."""
    nums = [-10, 5, -10, 5]
    # -10 ^ 5 ^ -10 ^ 5 = 0
    assert single_number(nums) == 0

def test_single_number_single_negative_odd():
    """Test case where the single number is negative and appears an odd number of times."""
    nums = [-1, 2, -1, 2, -1]
    # -1 ^ 2 ^ -1 ^ 2 ^ -1 = (-1^ -1) ^ (2^2) ^ -1 = 0 ^ 0 ^ -1 = -1
    assert single_number(nums) == -1

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import single_number

# FIX: Test case for the absolute smallest non-empty list containing the single number.
def test_single_number_smallest_case():
    """Tests the function with the smallest possible list containing a single number."""
    # If nums = [1], the XOR sum is 1.
    assert single_number([1]) == 1

# FIX: Test case for an empty list. Based on the docstring: "Else if all numbers appear twice, returns 0."
# For an empty list, no numbers appear, so the XOR sum (starting at 0) should be 0.
def test_single_number_empty_list():
    """Tests the function with an empty list, expecting 0 based on the logic (initial XOR value)."""
    assert single_number([]) == 0

# FIX: Test case where the single number is 0.
def test_single_number_zero_is_single():
    """Tests the case where 0 is the single unique number."""
    # If nums = [1, 1, 0], XOR is 1^1^0 = 0.
    # If nums = [1, 1, 1, 0], XOR is 1^1^1^0 = 0^0 = 0. Wait, this is wrong.
    # If nums = [1, 1, 0], the single number is 0.
    # XOR: 0 ^ 1 ^ 1 ^ 0 = 0. Correct.
    assert single_number([1, 1, 0]) == 0

# FIX: Test case where the single number is 0 and it's the only element.
def test_single_number_zero_only():
    """Tests the case where the list contains only [0]."""
    assert single_number([0]) == 0

# FIX: Test case with negative numbers, ensuring XOR handles them correctly.
def test_single_number_negative_numbers_mixed():
    """Tests the function with a mix of positive and negative integers."""
    # Test: [-5, 2, -5, 3, 2] -> Single number is 3.
    # XOR: -5 ^ 2 ^ -5 ^ 3 ^ 2
    # (-5 ^ -5) = 0
    # (2 ^ 2) = 0
    # 0 ^ 3 = 3
    assert single_number([-5, 2, -5, 3, 2]) == 3

# FIX: Test case with a larger set of numbers, ensuring the linear time complexity holds.
def test_single_number_larger_set():
    """Tests a larger set of numbers to confirm the XOR accumulation works correctly."""
    # Test: [1, 2, 3, 1, 2, 4, 4] -> Single number is 3.
    # XOR: 1^2^3^1^2^4^4
    # (1^1) = 0
    # (2^2) = 0
    # (4^4) = 0
    # 0 ^ 3 = 3
    assert single_number([1, 2, 3, 1, 2, 4, 4]) == 3

# FIX: Test case where all numbers appear exactly twice (should return 0).
def test_single_number_all_pairs_return_zero():
    """Tests the condition where every number appears exactly twice, expecting 0."""
    assert single_number([5, 5, 1, 1, 3, 3]) == 0

# FIX: Test case where an odd number of occurrences exists for a number other than 1.
def test_single_number_odd_occurrence_of_three():
    """Tests the case where one number appears three times and others twice."""
    # Test: [1, 2, 2, 3, 3, 3] -> Single number is 3.
    # XOR: 1 ^ 2 ^ 2 ^ 3 ^ 3 ^ 3
    # (2^2) = 0
    # (3^3) = 0
    # 1 ^ 0 ^ 3 = 1 ^ 3 = 2. Wait, the logic is: 1 ^ (2^2) ^ (3^3) ^ 3 = 1 ^ 0 ^ 0 ^ 3 = 1 ^ 3