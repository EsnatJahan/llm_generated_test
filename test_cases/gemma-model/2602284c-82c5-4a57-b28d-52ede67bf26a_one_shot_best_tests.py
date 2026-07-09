import pytest
from source_module import count

def test_count_example_1():
    """Test case for value = 4 and coins = [1, 2, 3], expected result is 4."""
    coins = [1, 2, 3]
    value = 4
    # Solutions: [1, 1, 1, 1], [1, 1, 2], [2, 2], [1, 3]
    assert count(coins, value) == 4

def test_count_example_2():
    """Test case for value = 10 and coins = [2, 5, 3, 6], expected result is 5."""
    coins = [2, 5, 3, 6]
    value = 10
    # Solutions: [2, 2, 2, 2, 2], [2, 2, 3, 3], [2, 2, 6], [2, 3, 5] and [5, 5]
    assert count(coins, value) == 5

def test_count_simple_case_single_coin():
    """Test case where there is only one coin type."""
    coins = [5]
    value = 15
    # Only one way: [5, 5, 5]
    assert count(coins, value) == 1
    
    coins = [5]
    value = 14
    # Zero ways
    assert count(coins, value) == 0

def test_count_value_zero():
    """Test case where the target value is 0. Should always be 1 (empty combination)."""
    coins = [1, 2, 3]
    value = 0
    # Base case in DP initialization handles this: dp_array[0] = 1
    assert count(coins, value) == 1

def test_count_value_less_than_min_coin():
    """Test case where the value is positive but smaller than the smallest coin."""
    coins = [5, 10]
    value = 3
    # Cannot make change
    assert count(coins, value) == 0

def test_count_large_value_small_coins():
    """Test case with a larger value and small coins."""
    coins = [1, 2]
    value = 5
    # Ways to make 5 with 1s and 2s:
    # [1, 1, 1, 1, 1]
    # [1, 1, 1, 2]
    # [1, 2, 2]
    # Total 3 ways
    assert count(coins, value) == 3

def test_count_large_value_complex_coins():
    """Test case with a larger value and a more complex set of coins."""
    coins = [2, 3, 5]
    value = 7
    # Solutions for 7:
    # [2, 2, 3]
    # [2, 5]
    # [3, 2, 2] (same as first)
    # [5, 2] (same as second)
    # Wait, let's trace DP:
    # dp = [1, 0, 0, 0, 0, 0, 0, 0] (size 8)
    # Coin 2: dp[2]+=dp[0]=1, dp[3]+=dp[1]=0, dp[4]+=dp[2]=1, dp[5]+=dp[3]=0, dp[6]+=dp[4]=1, dp[7]+=dp[5]=0
    # dp = [1, 0, 1, 0, 1, 0, 1, 0]
    # Coin 3: dp[3]+=dp[0]=1 -> dp[3]=1. dp[4]+=dp[1]=0 -> dp[4]=1. dp[5]+=dp[2]=1 -> dp[5]=1. dp[6]+=dp[3]=1 -> dp[6]=2. dp[7]+=dp[4]=1 -> dp[7]=1.
    # dp = [1, 0, 1, 1, 1, 1, 2, 1]
    # Coin 5: dp[5]+=dp[0]=1 -> dp[5]=2. dp[6]+=