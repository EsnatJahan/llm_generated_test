import pytest
from source_module import count

def test_example_case_1():
    """Test the example case: value = 4, coins = [1, 2, 3]. Expected result is 4."""
    coins = [1, 2, 3]
    value = 4
    # Solutions: [1, 1, 1, 1], [1, 1, 2], [2, 2], [1, 3]
    expected_output = 4
    assert count(coins, value) == expected_output

def test_example_case_2():
    """Test the second example case: value = 10, coins = [2, 5, 3, 6]. Expected result is 5."""
    coins = [2, 5, 3, 6]
    value = 10
    # Solutions: [2, 2, 2, 2, 2], [2, 2, 3, 3], [2, 2, 6], [2, 3, 5] and [5, 5]
    expected_output = 5
    assert count(coins, value) == expected_output

def test_simple_case_only_one_coin():
    """Test case where only one coin is available."""
    coins = [5]
    value = 15
    # Only one way: [5, 5, 5]
    expected_output = 1
    assert count(coins, value) == expected_output

def test_simple_case_value_less_than_min_coin():
    """Test case where the value is less than the smallest coin."""
    coins = [5, 10]
    value = 3
    # Cannot make change
    expected_output = 0
    assert count(coins, value) == expected_output

def test_value_zero():
    """Test the edge case where the target value is 0. Should always be 1 (empty combination)."""
    coins = [1, 2, 3]
    value = 0
    # dp_array initialized as [1] + [0] * 0, which is [1]. Returns dp_array[0] = 1.
    expected_output = 1
    assert count(coins, value) == expected_output

def test_value_one_with_one_coin():
    """Test case where value is 1 and coin is 1."""
    coins = [1]
    value = 1
    # Solution: [1]
    expected_output = 1
    assert count(coins, value) == expected_output

def test_value_one_with_no_one_coin():
    """Test case where value is 1 but no coin is 1."""
    coins = [2, 3]
    value = 1
    # Cannot make change
    expected_output = 0
    assert count(coins, value) == expected_output

def test_larger_value_and_coins():
    """Test a slightly larger scenario to ensure DP logic holds."""
    coins = [1, 3, 4]
    value = 6
    # Solutions for 6 with [1, 3, 4]:
    # [1, 1, 1, 1, 1, 1]
    # [1, 1, 1, 3]
    # [1, 1, 4]
    # [3, 3]
    # Total: 4 ways
    expected_output = 4
    assert count(coins, value) == expected_output

def test_value_large_and_coins_with_gaps():
    """Test a larger value with coins that have gaps."""
    coins = [5, 8]
    value = 13
    # Solutions for 13 with [5, 8]:
    # [5, 8] (1 way)
    expected_output = 1
    assert count(coins, value) == expected_output

def test_value_large_and_many_coins():
    """Test a scenario with many coins."""
    coins = [1, 2, 5, 10]
    value = 10
    # This is a standard change-making problem.
    # Solutions for 10 with [1, 2, 5, 10] should be 10 (since coin 1 exists,