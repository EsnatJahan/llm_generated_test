import pytest
from source_module import max_profit

def test_max_profit_example_case():
    """Tests the provided example case where a profit of 5 is expected."""
    prices = [7, 1, 5, 3, 6, 4]
    expected_profit = 5
    assert max_profit(prices) == expected_profit

def test_max_profit_no_profit_decreasing():
    """Tests a case where prices are strictly decreasing, resulting in zero profit."""
    prices = [7, 6, 4, 3, 1]
    expected_profit = 0
    assert max_profit(prices) == expected_profit

def test_max_profit_all_increasing():
    """Tests a case where prices are strictly increasing, resulting in zero profit."""
    prices = [1, 2, 3, 4, 5]
    expected_profit = 4  # Buy at 1, sell at 5
    assert max_profit(prices) == expected_profit

def test_max_profit_single_transaction():
    """Tests a list with only two prices."""
    prices = [10, 20]
    expected_profit = 10
    assert max_profit(prices) == expected_profit

def test_max_profit_empty_list():
    """Tests the edge case where the input list is empty."""
    prices = []
    expected_profit = 0
    assert max_profit(prices) == expected_profit

def test_max_profit_single_element():
    """Tests the edge case where the input list contains only one element."""
    prices = [5]
    expected_profit = 0
    assert max_profit(prices) == expected_profit

def test_max_profit_with_duplicates():
    """Tests a case with duplicate prices."""
    prices = [2, 4, 2, 8]
    # Buy at 2 (first occurrence), sell at 8 -> Profit 6
    expected_profit = 6
    assert max_profit(prices) == expected_profit

def test_max_profit_profit_in_middle():
    """Tests a case where the maximum profit occurs in the middle of the list."""
    prices = [10, 2, 5, 1, 8]
    # Buy at 1, sell at 8 -> Profit 7
    expected_profit = 7
    assert max_profit(prices) == expected_profit

def test_max_profit_large_numbers():
    """Tests with larger integer values."""
    prices = [100, 10, 50, 20]
    # Buy at 10, sell at 50 -> Profit 40
    expected_profit = 40
    assert max_profit(prices) == expected_profit

def test_max_profit_complex_scenario():
    """Tests a more complex scenario involving dips and rises."""
    prices = [3, 5, 1, 8, 2, 10]
    # Buy at 1 (index 2), sell at 10 (index 5) -> Profit 9
    expected_profit = 9
    assert max_profit(prices) == expected_profit