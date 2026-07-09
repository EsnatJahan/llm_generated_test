import pytest
from source_module import max_contiguous_subsequence_sum

def test_empty_array():
    """Test case for an empty input array, which should return 0."""
    arr = []
    expected_output = 0
    assert max_contiguous_subsequence_sum(arr) == expected_output

def test_all_positive_numbers():
    """Test case with all positive numbers, where the sum of all elements is the result."""
    arr = [1, 2, 3, 4, 5]
    # Expected: 1 + 2 + 3 + 4 + 5 = 15
    expected_output = 15
    assert max_contiguous_subsequence_sum(arr) == expected_output

def test_mixed_positive_and_negative_example_1():
    """Test case based on Example1 from the description: [-2, 3, 8, -1, 4] -> 14 (Subsequence {3, 8, -1, 4})"""
    arr = [-2, 3, 8, -1, 4]
    # Tracing the logic:
    # i=0, arr[0]=-2: curr_sub_sum = -2, max_till_now = -2
    # i=1, arr[1]=3: curr_sub_sum + arr[1] = -2 + 3 = 1. arr[1] = 3. 1 < 3 is True. curr_sub_sum = 3. max_till_now = 3
    # i=2, arr[2]=8: curr_sub_sum + arr[2] = 3 + 8 = 11. arr[2] = 8. 11 < 8 is False. curr_sub_sum = 11. max_till_now = 11
    # i=3, arr[3]=-1: curr_sub_sum + arr[3] = 11 + (-1) = 10. arr[3] = -1. 10 < -1 is False. curr_sub_sum = 10. max_till_now = 11
    # i=4, arr[4]=4: curr_sub_sum + arr[4] = 10 + 4 = 14. arr[4] = 4. 14 < 4 is False. curr_sub_sum = 14. max_till_now = 14
    expected_output = 14
    assert max_contiguous_subsequence_sum(arr) == expected_output

def test_example_2():
    """Test case based on Example2: [-1, 1, 0] -> {1} -> 1"""
    arr = [-1, 1, 0]
    # Tracing the logic:
    # i=0, arr[0]=-1: curr_sub_sum = -1, max_till_now = -1
    # i=1, arr[1]=1: curr_sub_sum + arr[1] = -1 + 1 = 0. arr[1] = 1. 0 < 1 is True. curr_sub_sum = 1. max_till_now = 1
    # i=2, arr[2]=0: curr_sub_sum + arr[2] = 1 + 0 = 1. arr[2] = 0. 1 < 0 is False. curr_sub_sum = 1. max_till_now = 1
    expected_output = 1
    assert max_contiguous_subsequence_sum(arr) == expected_output

def test_all_negative_numbers_example_3():
    """Test case based on Example3: [-1, -3, -4] -> -1"""
    arr = [-1, -3, -4]
    # Tracing the logic:
    # i=0, arr[0]=-1: curr_sub_sum = -1, max_till_now = -1
    # i=1, arr[1]=-3: curr_sub_sum + arr[1] = -1 + (-3) = -4. arr[1] = -3. -4 < -3 is True. curr_sub_sum = -3. max_till_now = -1
    # i=2, arr[2]=-4: curr_sub_sum + arr[2] =