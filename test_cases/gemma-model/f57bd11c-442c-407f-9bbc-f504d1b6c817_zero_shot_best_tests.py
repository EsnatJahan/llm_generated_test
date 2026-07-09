import pytest
from source_module import exponential_moving_average
from collections.abc import Iterator

def test_exponential_moving_average_docstring_example():
    """
    Tests the function against the example provided in the docstring.
    """
    prices = [2, 5, 3, 8.2, 6, 9, 10]
    window_size = 3
    expected_result = (2, 3.5, 3.25, 5.725, 5.8625, 7.43125, 8.715625)
    
    result = tuple(exponential_moving_average(iter(prices), window_size))
    assert result == expected_result

def test_exponential_moving_average_window_size_one():
    """
    Tests EMA calculation with a window size of 1.
    alpha = 2 / (1 + 1) = 1.0
    For i <= 1: moving_average = stock_price (if i=0) or (0 + stock_price) * 0.5 (if i=1)
    For i > 1: moving_average = 1.0 * stock_price + 0.0 * moving_average_prev
    """
    prices = [10, 20, 30, 40]
    window_size = 1
    
    # i=0 (price=10): i <= window_size (0 <= 1). moving_average = 10 (since i=0)
    # Yield 10.0
    
    # i=1 (price=20): i <= window_size (1 <= 1). moving_average = (10 + 20) * 0.5 = 15.0
    # Yield 15.0
    
    # i=2 (price=30): i > window_size. alpha = 1.0. moving_average = 1.0 * 30 + 0.0 * 15.0 = 30.0
    # Yield 30.0
    
    # i=3 (price=40): i > window_size. alpha = 1.0. moving_average = 1.0 * 40 + 0.0 * 30.0 = 40.0
    # Yield 40.0
    
    expected_result = (10.0, 15.0, 30.0, 40.0)
    result = tuple(exponential_moving_average(iter(prices), window_size))
    assert result == expected_result

def test_exponential_moving_average_window_size_two():
    """
    Tests EMA calculation with a window size of 2.
    alpha = 2 / (1 + 2) = 2/3
    """
    prices = [10, 20, 30, 40]
    window_size = 2
    alpha = 2 / 3
    one_minus_alpha = 1 / 3

    # i=0 (price=10): i <= 2. moving_average = 10.0
    # Yield 10.0
    
    # i=1 (price=20): i <= 2. moving_average = (10 + 20) * 0.5 = 15.0
    # Yield 15.0
    
    # i=2 (price=30): i <= 2. moving_average = (15.0 + 30) * 0.5 = 22.5
    # Yield 22.5
    
    # i=3 (price=40): i > 2. moving_average = alpha * 40 + (1 - alpha) * 22.5
    # moving_average = (2/3) * 40 + (1/3) * 22.5
    # moving_average = 80/3 + 22.5/3 = (80 + 22.5) / 3 = 102.5 / 3 = 34.1666...
    # Expected: 34.166666666666664