import pytest
from source_module import find_missing_number, find_missing_number2

def test_find_missing_number_example():
    """
    Tests find_missing_number with the example provided in the docstring.
    Input: [4, 1, 3, 0, 6, 5, 2]
    Expected Output: 7
    """
    nums = [4, 1, 3, 0, 6, 5, 2]
    expected = 7
    assert find_missing_number(nums) == expected

def test_find_missing_number_empty_list():
    """
    Tests find_missing_number with an empty list.
    If nums is [], the loop doesn't run. missing starts at 0.
    The sequence range is [0..n], where n=0. The expected missing number is 0 (if we consider the sequence [0]).
    However, based on the XOR logic: missing starts at 0. Loop doesn't run. Returns 0.
    """
    nums = []
    expected = 0
    assert find_missing_number(nums) == expected

def test_find_missing_number_complete_sequence_starting_at_zero():
    """
    Tests find_missing_number when the sequence is complete up to the last element,
    and the missing number is n+1 (where n is the length of nums).
    If nums = [0, 1, 2], n=3. The range is [0..3]. Missing should be 3.
    """
    nums = [0, 1, 2]
    # i=0, num=0: missing = 0 ^ 0 ^ 1 = 1
    # i=1, num=1: missing = 1 ^ 1 ^ 2 = 2
    # i=2, num=2: missing = 2 ^ 2 ^ 3 = 3
    expected = 3
    assert find_missing_number(nums) == expected

def test_find_missing_number_missing_first_element():
    """
    Tests find_missing_number where the first element is missing (e.g., sequence starts at 1).
    If nums = [1, 2, 3], n=3. Range [0..3]. Missing should be 0.
    # i=0, num=1: missing = 0 ^ 1 ^ 1 = 0
    # i=1, num=2: missing = 0 ^ 2 ^ 2 = 0
    # i=2, num=3: missing = 0 ^ 3 ^ 3 = 0
    """
    nums = [1, 2, 3]
    expected = 0
    assert find_missing_number(nums) == expected

def test_find_missing_number_missing_last_element():
    """
    Tests find_missing_number where the last element is missing.
    If nums = [0, 1, 3], n=3. Range [0..3]. Missing should be 2.
    # i=0, num=0: missing = 0 ^ 0 ^ 1 = 1
    # i=1, num=1: missing = 1 ^ 1 ^ 2 = 2
    # i=2, num=3: missing = 2 ^ 3 ^ 3 = 2
    """
    nums = [0, 1, 3]
    expected = 2
    assert find_missing_number(nums) == expected