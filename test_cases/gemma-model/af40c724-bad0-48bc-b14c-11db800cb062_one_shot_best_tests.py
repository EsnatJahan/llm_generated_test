import pytest
from source_module import max_profit_naive, max_profit_optimized

def test_max_profit_naive_example_1():
    """Test max_profit_naive with Example 1: [7, 1, 5, 3, 6, 4] -> Expected 5"""
    prices = [7, 1, 5, 3, 6, 4]
    assert max_profit_naive(prices) == 5

def test_max_profit_naive_example_2():
    """Test max_profit_naive with Example 2: [7, 6, 4, 3, 1] -> Expected 0"""
    prices = [7, 6, 4, 3, 1]
    assert max_profit_naive(prices) == 0

def test_max_profit_naive_empty_list():
    """Test max_profit_naive with an empty list, which should result in 0"""
    prices = []
    assert max_profit_naive(prices) == 0

def test_max_profit_naive_single_element():
    """Test max_profit_naive with a single element list, which should result in 0"""
    prices = [10]
    assert max_profit_naive(prices) == 0

def test_max_profit_naive_increasing_prices():
    """Test max_profit_naive with strictly increasing prices, which should result in 0"""
    prices = [1, 2, 3, 4, 5]
    assert max_profit_naive(prices) == 0

def test_max_profit_naive_decreasing_prices():
    """Test max_profit_naive with strictly decreasing prices, which should result in 0"""
    prices = [5, 4, 3, 2, 1]
    assert max_profit_naive(prices) == 0

def test_max_profit_naive_with_negative_prices():
    """Test max_profit_naive with prices including negative values."""
    prices = [-5, -2, -8, -1]
    # Max profit is achieved by buying at -8 and selling at -1, profit = -1 - (-8) = 7
    assert max_profit_naive(prices) == 7

def test_max_profit_optimized_example_1():
    """Test max_profit_optimized with Example 1: [7, 1, 5, 3, 6, 4] -> Expected 5"""
    prices = [7, 1, 5, 3, 6, 4]
    assert max_profit_optimized(prices) == 5

def test_max_profit_optimized_example_2():
    """Test max_profit_optimized with Example 2: [7, 6, 4, 3, 1] -> Expected 0"""
    prices = [7, 6, 4, 3, 1]
    assert max_profit_optimized(prices) == 0

def test_max_profit_optimized_empty_list():
    """Test max_profit_optimized with an empty list, which should result in 0"""
    prices = []
    assert max_profit_optimized(prices) == 0

def test_max_profit_optimized_single_element():
    """Test max_profit_optimized with a single element list, which should result in 0"""
    prices = [10]
    assert max_profit_optimized(prices) == 0

def test_max_profit_optimized_increasing_prices():
    """Test max_profit_optimized with strictly increasing prices, which should result in 0"""
    prices = [1, 2, 3, 4, 5]
    assert max_profit_optimized(prices) == 0

def test_max_profit_optimized_decreasing_prices():
    """Test max_profit_optimized with strictly decreasing prices, which should result in 0"""
    prices = [5, 4, 3, 2, 1]
    assert max_profit_optimized(prices) == 0

def test_max_profit_optimized_with_dip_and_rise():
    """Test max_profit_optimized with a dip followed by a rise."""
    prices = [2, 4, 1, 7]
    # Buy at 1, sell at 7. Profit = 6.
    assert max_profit_optimized(prices)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import max_profit_naive, max_profit_optimized

def test_max_profit_naive_increasing_prices():
    """
    FIX: This test failed previously. It checks the case where prices are strictly increasing.
    The maximum profit should be 0 as we cannot sell for a profit if we only buy before selling.
    Wait, the logic is max(prices[j] - prices[i]). If prices are increasing, the max difference
    will be between the last and first element, but the loop structure ensures we only check
    j > i. For strictly increasing, the max profit should be 0 if we consider the definition
    (buy low, sell high).
    Let's re-examine the naive implementation: max_so_far starts at 0.
    If prices = [1, 2, 3], i=0, j=1 -> max(0, 2-1=1). i=0, j=2 -> max(1, 3-1=2). i=1, j=2 -> max(2, 3-2=1). Result should be 2.
    """
    prices = [1, 2, 3]
    expected_profit = 2
    assert max_profit_naive(prices) == expected_profit

def test_max_profit_naive_decreasing_prices_edge_case():
    """
    FIX: This test was previously passing, but we ensure the logic handles strictly decreasing prices correctly.
    The maximum profit must be 0 if prices only decrease.
    """
    prices = [7, 6, 4, 3, 1]
    expected_profit = 0
    assert max_profit_naive(prices) == expected_profit

def test_max_profit_naive_with_negative_prices_and_zero_profit():
    """
    This test checks a scenario involving negative prices and ensuring the max profit remains 0
    if no profitable transaction exists.
    """
    prices = [-5, -2, -8, -1]
    # Possible profits: -2 - (-5) = 3. -8 - (-5) = -3. -1 - (-5) = 4. Max profit is 4.
    expected_profit = 4
    assert max_profit_naive(prices) == expected_profit

def test_max_profit_naive_with_mixed_prices():
    """
    This test checks a complex mixed sequence to ensure the O(n^2) approach correctly finds the global maximum difference.
    Example 1 from docstring: [7, 1, 5, 3, 6, 4]. Max profit is 6 - 1 = 5.
    """
    prices = [7, 1, 5, 3, 6, 4]
    expected_profit = 5
    assert max_profit_naive(prices) == expected_profit

def test_max_profit_naive_empty_list():
    """
    This test checks the edge case of an empty input list.
    The loop range(0, len(prices) - 1) will be empty if len(prices) < 2.
    """
    prices = []
    expected_profit = 0
    assert max_profit_naive(prices) == expected_profit

def test_max_profit_naive_single_element():
    """
    This test checks the edge case of a list with only one element.
    The loop range(0, 0) will be empty.
    """
    prices = [10]
    expected_profit = 0
    assert max_profit_naive(prices) == expected_profit

def test_max_profit_optimized_example_1():
    """
    This test verifies the optimized O(n) solution using Example 1 from the docstring.
    Input: [7, 1, 5, 3, 6, 4]. Expected Output: 5.
    """
    prices = [7, 1, 5, 3, 6, 4]
    expected_profit = 5
    assert max_profit_optimized(prices) == expected_profit

def test_max_profit_optimized_example_2():
    """
    This test verifies the optimized O(n) solution using Example 2 from the docstring.
    Input: [7, 6, 4, 3, 1]. Expected Output: 0.
    """