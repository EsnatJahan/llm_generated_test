import pytest
from source_module import max_contiguous_subsequence_sum

def test_max_contiguous_subsequence_sum_example1():
    """Test case based on Example1: [-2, 3, 8, -1, 4] should yield 14 (from [3, 8, -1, 4])"""
    arr = [-2, 3, 8, -1, 4]
    # Tracing the logic for [-2, 3, 8, -1, 4]:
    # i=0, arr[0]=-2: curr_sub_sum = -2. max_till_now = max(-2, -2) = -2
    # i=1, arr[1]=3: curr_sub_sum + arr[1] = -2 + 3 = 1. arr[1] = 3. Since 1 < 3, curr_sub_sum = 3. max_till_now = max(-2, 3) = 3
    # i=2, arr[2]=8: curr_sub_sum + arr[2] = 3 + 8 = 11. arr[2] = 8. Since 11 >= 8, curr_sub_sum = 11. max_till_now = max(3, 11) = 11
    # i=3, arr[3]=-1: curr_sub_sum + arr[3] = 11 + (-1) = 10. arr[3] = -1. Since 10 >= -1, curr_sub_sum = 10. max_till_now = max(11, 10) = 11
    # i=4, arr[4]=4: curr_sub_sum + arr[4] = 10 + 4 = 14. arr[4] = 4. Since 14 >= 4, curr_sub_sum = 14. max_till_now = max(11, 14) = 14
    assert max_contiguous_subsequence_sum(arr) == 14

def test_max_contiguous_subsequence_sum_example2():
    """Test case based on Example2: [-1, 1, 0] should yield 1 (from [1])"""
    arr = [-1, 1, 0]
    # Tracing the logic for [-1, 1, 0]:
    # i=0, arr[0]=-1: curr_sub_sum = -1. max_till_now = max(-1, -1) = -1
    # i=1, arr[1]=1: curr_sub_sum + arr[1] = -1 + 1 = 0. arr[1] = 1. Since 0 < 1, curr_sub_sum = 1. max_till_now = max(-1, 1) = 1
    # i=2, arr[2]=0: curr_sub_sum + arr[2] = 1 + 0 = 1. arr[2] = 0. Since 1 >= 0, curr_sub_sum = 1. max_till_now = max(1, 1) = 1
    assert max_contiguous_subsequence_sum(arr) == 1

def test_max_contiguous_subsequence_sum_example3():
    """Test case based on Example3: [-1, -3, -4] should yield -1 (from [-1])"""
    arr = [-1, -3, -4]
    # Tracing the logic for [-1, -3, -4]:
    # i=0, arr[0]=-1: curr_sub_sum = -1. max_till_now = max(-1, -1) = -1
    # i=1, arr[1]=-3: curr_sub_sum + arr[1] = -1 + (-3) = -4. arr[1] = -3. Since -4 < -3, curr_sub_sum = -3. max_till_now = max(-1, -3) = -1
    # i=2, arr[2]=-4: curr_sub_sum + arr[2] = -3 + (-4) = -7. arr[2] = -4. Since -7 < -4, curr_sub_sum = -4. max_till_now = max(-1, -4)