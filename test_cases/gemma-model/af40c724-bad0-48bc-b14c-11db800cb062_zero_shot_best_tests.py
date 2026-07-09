import pytest
from source_module import max_profit_naive, max_profit_optimized

def test_max_profit_naive_example_1():
    """Test max_profit_naive with Example 1 from the docstring."""
    prices = [7, 1, 5, 3, 6, 4]
    # Expected output is 5 (6 - 1)
    assert max_profit_naive(prices) == 5

def test_max_profit_naive_example_2():
    """Test max_profit_naive with Example 2 from the docstring (no profit)."""
    prices = [7, 6, 4, 3, 1]
    # Expected output is 0
    assert max_profit_naive(prices) == 0

def test_max_profit_naive_strictly_decreasing():
    """Test max_profit_naive for a strictly decreasing sequence."""
    prices = [10, 8, 5, 2]
    # Expected output is 0
    assert max_profit_naive(prices) == 0

def test_max_profit_naive_strictly_increasing():
    """Test max_profit_naive for a strictly increasing sequence."""
    prices = [1, 2, 3, 4, 5]
    # Expected output is 4 (5 - 1)
    assert max_profit_naive(prices) == 4

def test_max_profit_naive_single_transaction():
    """Test max_profit_naive with a simple single profitable transaction."""
    prices = [2, 4, 1]
    # Expected output is 2 (4 - 2)
    assert max_profit_naive(prices) == 2

def test_max_profit_naive_empty_list():
    """Test max_profit_naive with an empty list."""
    prices = []
    # The loop range(0, -1) will be empty, max_so_far initialized to 0.
    assert max_profit_naive(prices) == 0

def test_max_profit_naive_single_element():
    """Test max_profit_naive with a single element list."""
    prices = [10]
    # The loop range(0, 0) will be empty, max_so_far initialized to 0.
    assert max_profit_naive(prices) == 0

def test_max_profit_naive_with_duplicates():
    """Test max_profit_naive when prices contain duplicates."""
    prices = [1, 5, 5, 2, 8]
    # Potential profits: 5-1=4, 5-1=4, 8-1=7, 5-2=3, 8-2=6. Max is 7.
    assert max_profit_naive(prices) == 7

def test_max_profit_naive_with_negative_prices():
    """Test max_profit_naive with negative prices where profit is still possible."""
    prices = [-5, -2, -8, -1]
    # Potential profits: -2 - (-5) = 3. Max is 3.
    assert max_profit_naive(prices) == 3

def test_max_profit_optimized_example_1():
    """Test max_profit_optimized with Example 1 from the docstring."""
    prices = [7, 1, 5, 3, 6, 4]
    # Expected output is 5
    assert max_profit_optimized(prices) == 5

def test_max_profit_optimized_example_2():
    """Test max_profit_optimized with Example 2 from the docstring (no profit)."""
    prices = [7, 6, 4, 3, 1]
    # Expected output is 0
    assert max_profit_optimized(prices) == 0

def test_max_profit_optimized_strictly_increasing():
    """Test max_profit_optimized for a strictly increasing sequence."""
    prices = [1, 2, 3, 4, 5]
    # Expected output is 4
    assert max_profit_optimized(prices) == 4

def test_max_profit_optimized_strictly_decreasing():
    """Test max_profit_optimized for a strictly decreasing sequence."""
    prices = [5, 4, 3, 2, 1]
    # Expected output is 0
    assert max_profit_

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import max_profit_naive, max_profit_optimized

def test_max_profit_naive_example_1():
    """Test max_profit_naive with Example 1: [7, 1, 5, 3, 6, 4] expected output 5."""
    # FIX: Re-testing the provided example to ensure correctness based on the O(n^2) logic.
    prices = [7, 1, 5, 3, 6, 4]
    assert max_profit_naive(prices) == 5

def test_max_profit_naive_example_2():
    """Test max_profit_naive with Example 2: [7, 6, 4, 3, 1] expected output 0."""
    # FIX: Re-testing the provided example where no profit is possible.
    prices = [7, 6, 4, 3, 1]
    assert max_profit_naive(prices) == 0

def test_max_profit_naive_strictly_decreasing():
    """Test max_profit_naive with a strictly decreasing sequence, expecting 0 profit."""
    # FIX: Ensuring the logic handles strictly decreasing arrays correctly (max profit should be 0).
    prices = [10, 8, 5, 2, 1]
    assert max_profit_naive(prices) == 0

def test_max_profit_naive_strictly_increasing():
    """Test max_profit_naive with a strictly increasing sequence, expecting the total difference."""
    # FIX: Ensuring the logic correctly finds the maximum difference in a strictly increasing array.
    prices = [1, 2, 3, 4, 5]
    assert max_profit_naive(prices) == 4

def test_max_profit_naive_single_transaction():
    """Test max_profit_naive with a simple single profitable transaction."""
    # FIX: A basic test case for a clear profit scenario.
    prices = [1, 5, 2, 8]  # Max profit is 8 - 1 = 7
    assert max_profit_naive(prices) == 7

def test_max_profit_naive_empty_list():
    """Test max_profit_naive with an empty list, expecting 0 profit."""
    # FIX: Testing the edge case of an empty input list.
    prices = []
    assert max_profit_naive(prices) == 0

def test_max_profit_naive_single_element():
    """Test max_profit_naive with a single element list, expecting 0 profit."""
    # FIX: Testing the edge case of a list with only one element (cannot transact).
    prices = [10]
    assert max_profit_naive(prices) == 0

def test_max_profit_naive_with_duplicates():
    """Test max_profit_naive with prices containing duplicates."""
    # FIX: Testing a case with duplicate prices to ensure the O(n^2) logic handles it correctly.
    prices = [2, 4, 2, 8]  # Max profit is 8 - 2 = 6
    assert max_profit_naive(prices) == 6

def test_max_profit_naive_complex_case():
    """Test max_profit_naive with a more complex sequence."""
    # FIX: Testing a sequence that requires checking multiple pairs.
    prices = [10, 2, 5, 1, 8] # Max profit is 8 - 1 = 7
    assert max_profit_naive(prices) == 7

def test_max_profit_optimized_example_1():
    """Test max_profit_optimized with Example 1: [7, 1, 5, 3, 6, 4] expected output 5."""
    # FIX: Testing the optimized version against the known example.
    prices = [7, 1, 5, 3, 6, 4]
    assert max_profit_optimized(prices) == 5

def test_max_profit_optimized_example_2():
    """Test max_profit_optimized with Example 2: [7, 6, 4, 3, 1] expected output 0."""
    # FIX: Testing the optimized version against the known zero-profit example.
    prices = [7, 6, 4, 3, 1]