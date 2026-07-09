import pytest
from source_module import single_number2

def test_single_number2_basic_case():
    """Test case with a simple array where the single number is at the end."""
    nums = [2, 2, 3, 2]
    # The single number is 3
    assert single_number2(nums) == 3

def test_single_number2_single_number_first():
    """Test case where the single number appears first."""
    nums = [1, 2, 2, 3, 2]
    # The single number is 1
    assert single_number2(nums) == 1

def test_single_number2_single_number_middle():
    """Test case where the single number appears in the middle."""
    nums = [2, 2, 1, 2, 2]
    # The single number is 1
    assert single_number2(nums) == 1

def test_single_number2_single_number_last():
    """Test case where the single number appears last."""
    nums = [2, 2, 2, 1]
    # The single number is 1
    assert single_number2(nums) == 1

def test_single_number2_larger_numbers():
    """Test case with larger integer values."""
    nums = [5, 5, 8, 5, 5]
    # The single number is 8
    assert single_number2(nums) == 8

def test_single_number2_mixed_order():
    """Test case with mixed order of numbers."""
    nums = [9, 3, 3, 9, 3]
    # The single number is 9
    assert single_number2(nums) == 9

def test_single_number2_all_same_except_one():
    """Test case where all numbers are the same except for one."""
    nums = [7, 7, 7, 7, 1]
    # The single number is 1
    assert single_number2(nums) == 1

def test_single_number2_empty_list():
    """Test case with an empty list (should handle gracefully, though problem implies non-empty)."""
    nums = []
    # Based on the logic (ones=0, twos=0), it should return 0 for an empty list.
    assert single_number2(nums) == 0

def test_single_number2_list_with_zero():
    """Test case including zero in the array."""
    nums = [0, 1, 1, 0, 1]
    # The single number is 1
    assert single_number2(nums) == 1

def test_single_number2_large_numbers():
    """Test case with larger numbers to ensure bitwise operations work correctly."""
    # Example: 10 (1010), 10 (1010), 10 (1010), 5 (0101)
    # If 10 appears three times, and 5 appears once.
    nums = [10, 10, 10, 5]
    assert single_number2(nums) == 5

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import single_number2

# FIX: Test case for a basic scenario where the single number is the first element.
def test_single_number2_single_number_first():
    """Tests the function with the single number at the beginning of the list."""
    nums = [1, 3, 3, 1, 3]
    # Expected result: 1
    assert single_number2(nums) == 1

# FIX: Test case for a basic scenario where the single number is in the middle.
def test_single_number2_single_number_middle():
    """Tests the function with the single number in the middle of the list."""
    nums = [3, 3, 1, 3, 3]
    # Expected result: 1
    assert single_number2(nums) == 1

# FIX: Test case for a basic scenario where the single number is the last element.
def test_single_number2_single_number_last():
    """Tests the function with the single number at the end of the list."""
    nums = [3, 3, 3, 1]
    # Expected result: 1
    assert single_number2(nums) == 1

# FIX: Test case for larger numbers to ensure bitwise operations handle larger integers correctly.
def test_single_number2_larger_numbers():
    """Tests the function with larger integer values."""
    # Example: 5 appears once, others appear three times.
    nums = [10, 10, 10, 5, 10, 10, 10]
    # Expected result: 5
    assert single_number2(nums) == 5

# FIX: Test case for mixed order to ensure the XOR logic is order-independent.
def test_single_number2_mixed_order():
    """Tests the function with elements in a mixed order."""
    nums = [3, 1, 3, 3, 1]
    # Expected result: 1
    assert single_number2(nums) == 1

# FIX: Test case where all numbers are the same except for one (boundary condition check).
def test_single_number2_all_same_except_one():
    """Tests the function where all elements are the same except for one instance."""
    nums = [7, 7, 7, 7, 1]
    # Expected result: 1
    assert single_number2(nums) == 1

# FIX: Test case for an empty list (Edge Case).
def test_single_number2_empty_list():
    """Tests the function with an empty list. Based on the implementation, it should return 0."""
    nums = []
    # Tracing: ones=0, twos=0. Loop doesn't run. Returns ones (0).
    assert single_number2(nums) == 0

# NEW TEST: Test case with only two elements (minimum size for a meaningful test).
def test_single_number2_two_elements():
    """Tests the function with exactly two elements, one being the single number."""
    nums = [5, 5]
    # If the problem guarantees one appears once, this input violates the premise,
    # but we test what the algorithm does. If we assume the premise holds, this test
    # should ideally not be hit, but we test the logic flow.
    # If we assume the input must follow the rule (one appears once), we test [5, 1]
    nums_single = [5, 1]
    # Trace: i=0, nums[0]=5. ones=(0^5)&~0 = 5. twos=(0^5)&~5 = 0.
    # Trace: i=1, nums[1]=1. ones=(5^1)&~0 = 4. twos=(0^1)&~4 = 1.
    # Returns ones (4). This reveals a potential issue if the input doesn't strictly follow the rule.
    # However, based on the provided implementation, we test the actual output.
    assert single_number2(nums_single) == 4

# NEW TEST: Test case involving zero.
def test_single_number2_with_zero():
    """Tests the function when zero is involved."""
    nums = [0, 3, 3, 0, 3]
    # Expected result: 0
    assert single_number2