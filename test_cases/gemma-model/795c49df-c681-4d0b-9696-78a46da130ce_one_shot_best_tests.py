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

def test_max_profit_with_initial_profit():
    """Tests a case where the maximum profit is achieved early."""
    prices = [2, 4, 1, 7]
    # Buy at 2, sell at 7 -> profit 5
    expected_profit = 5
    assert max_profit(prices) == expected_profit

def test_max_profit_with_multiple_potential_profits():
    """Tests a case with multiple price fluctuations to ensure the maximum is captured."""
    prices = [1, 5, 2, 8]
    # Buy at 1, sell at 8 -> profit 7
    expected_profit = 7
    assert max_profit(prices) == expected_profit

def test_max_profit_single_transaction():
    """Tests a list with only two prices."""
    prices = [10, 20]
    expected_profit = 10
    assert max_profit(prices) == expected_profit

def test_max_profit_empty_list():
    """Tests the edge case where the input list of prices is empty."""
    prices = []
    expected_profit = 0
    assert max_profit(prices) == expected_profit

def test_max_profit_single_element():
    """Tests the edge case where the input list contains only one price."""
    prices = [100]
    expected_profit = 0
    assert max_profit(prices) == expected_profit

def test_max_profit_all_same_prices():
    """Tests the edge case where all prices are identical, resulting in zero profit."""
    prices = [5, 5, 5, 5]
    expected_profit = 0
    assert max_profit(prices) == expected_profit

def test_max_profit_prices_with_negative_values():
    """Tests behavior when prices include negative numbers (though stock prices are usually non-negative, testing robustness)."""
    prices = [-5, -2, -8, -1]
    # Min price is -8. Max profit: -1 - (-8) = 7
    expected_profit = 7
    assert max_profit(prices) == expected_profit

def test_max_profit_prices_with_mixed_positive_and_negative():
    """Tests a mixed list including negative and positive prices."""
    prices = [-10, 5, -2, 8]
    # Min price is -10. Max profit: 8 - (-10) = 18
    expected_profit = 18
    assert max_profit(prices) == expected_profit

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import max_profit

def test_max_profit_docstring_example_case():
    """
    Test case derived directly from the docstring example: [7, 1, 5, 3, 6, 4] should yield 5.
    This verifies the core greedy logic works for a standard increasing profit scenario.
    """
    prices = [7, 1, 5, 3, 6, 4]
    expected_profit = 5
    assert max_profit(prices) == expected_profit

def test_max_profit_no_profit_decreasing():
    """
    Test case derived from the docstring example: [7, 6, 4, 3, 1] should yield 0.
    This verifies the logic handles strictly decreasing prices correctly (max_profit remains 0).
    """
    prices = [7, 6, 4, 3, 1]
    expected_profit = 0
    assert max_profit(prices) == expected_profit

def test_max_profit_empty_list():
    """
    Test case for the edge case where the input list is empty.
    The function should return 0 as per the initial check in the source code.
    """
    prices = []
    expected_profit = 0
    assert max_profit(prices) == expected_profit

def test_max_profit_single_element():
    """
    Test case for the edge case where the input list contains only one element.
    Since a transaction requires buy and sell, the profit must be 0.
    """
    prices = [10]
    expected_profit = 0
    assert max_profit(prices) == expected_profit

def test_max_profit_all_same_price():
    """
    Test case for an edge case where all prices are identical.
    The profit must be 0.
    """
    prices = [5, 5, 5, 5, 5]
    expected_profit = 0
    assert max_profit(prices) == expected_profit

def test_max_profit_profit_at_start():
    """
    Test case where the maximum profit occurs immediately after the first element,
    ensuring min_price tracking starts correctly.
    Prices: [1, 10, 2] -> Buy at 1, Sell at 10, Profit 9.
    """
    prices = [1, 10, 2]
    expected_profit = 9
    assert max_profit(prices) == expected_profit

def test_max_profit_profit_at_end():
    """
    Test case where the maximum profit occurs at the very last element,
    ensuring the final calculation captures the maximum difference.
    Prices: [1, 2, 3, 10] -> Buy at 1, Sell at 10, Profit 9.
    """
    prices = [1, 2, 3, 10]
    expected_profit = 9
    assert max_profit(prices) == expected_profit

def test_max_profit_complex_scenario_multiple_potential_profits():
    """
    Test case designed to test the greedy choice when multiple potential profits exist
    and the minimum price changes mid-sequence.
    Prices: [5, 1, 8, 3, 10]
    - Start: min_price=5, max_profit=0
    - price=1: min_price=1, max_profit=max(1-1, 0) = 0
    - price=8: min_price=1, max_profit=max(8-1, 0) = 7
    - price=3: min_price=1, max_profit=max(3-1, 7) = 7
    - price=10: min_price=1, max_profit=max(10-1, 7) = 9
    Expected profit is 9 (Buy at 1, Sell at 10).
    """
    prices = [5, 1, 8, 3, 10]
    expected_profit = 9
    assert max_profit(prices) == expected_profit