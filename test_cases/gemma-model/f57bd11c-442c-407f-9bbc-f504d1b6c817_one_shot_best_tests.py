import pytest
from source_module import exponential_moving_average
from collections.abc import Iterator

def test_exponential_moving_average_docstring_example():
    """
    Tests the function against the example provided in the docstring.
    """
    prices = [2, 5, 3, 8.2, 6, 9, 10]
    window_size = 3
    expected_results = (2, 3.5, 3.25, 5.725, 5.8625, 7.43125, 8.715625)
    
    result_iterator = exponential_moving_average(iter(prices), window_size)
    assert tuple(result_iterator) == expected_results

def test_exponential_moving_average_window_size_one():
    """
    Tests EMA calculation with a window size of 1.
    alpha = 2 / (1 + 1) = 1.0
    For i <= window_size (i=0, 1):
        i=0 (price=p0): moving_average = p0
        i=1 (price=p1): moving_average = (p0 + p1) * 0.5
    For i > window_size:
        moving_average = 1.0 * stock_price + 0.0 * moving_average_prev (since alpha=1, 1-alpha=0)
        moving_average = stock_price
    """
    prices = [10.0, 20.0, 30.0, 40.0]
    window_size = 1
    
    # i=0 (price=10.0): moving_average = 10.0
    # i=1 (price=20.0): moving_average = (10.0 + 20.0) * 0.5 = 15.0
    # i=2 (price=30.0): moving_average = 30.0 (since i > window_size)
    # i=3 (price=40.0): moving_average = 40.0
    expected_results = (10.0, 15.0, 30.0, 40.0)
    
    result_iterator = exponential_moving_average(iter(prices), window_size)
    assert tuple(result_iterator) == expected_results

def test_exponential_moving_average_window_size_large():
    """
    Tests EMA calculation with a large window size, expecting initial SMA behavior.
    window_size = 100 (alpha will be very small)
    """
    prices = [10.0, 11.0, 12.0]
    window_size = 100
    
    # i=0 (price=10.0): moving_average = 10.0
    # i=1 (price=11.0): moving_average = (10.0 + 11.0) * 0.5 = 10.5
    # i=2 (price=12.0): moving_average = (10.5 + 12.0) * 0.5 = 11.25
    expected_results = (10.0, 10.5, 11.25)
    
    result_iterator = exponential_moving_average(iter(prices), window_size)
    assert tuple(result_iterator) == expected_results

def test_exponential_moving_average_invalid_window_size_zero():
    """
    Tests that a ValueError is raised when window_size is zero.
    """
    prices = [1.0, 2.0]
    with pytest.raises(ValueError, match="window_size must be > 0"):
        list(exponential_moving_average(iter(prices), 0))

def test_exponential_moving_average_invalid_window_size_negative():
    """
    Tests that a ValueError is raised when window_size is negative.
    """
    prices = [1.0, 2.0]
    with pytest.raises(ValueError, match="window_size must be > 0"):
        list(exponential_moving_average(iter(prices), -5))