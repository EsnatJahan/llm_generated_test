from collections.abc import Sequence
import pytest
from source_module import simple_moving_average

def test_sma_standard_case_window_3():
    """
    Tests the simple_moving_average function with a standard dataset and window size of 3,
    verifying the output matches the doctest example.
    """
    data = [10, 12, 15, 13, 14, 16, 18, 17, 19, 21]
    window_size = 3
    expected_result = [None, None, 12.33, 13.33, 14.0, 14.33, 16.0, 17.0, 18.0, 19.0]
    
    result = simple_moving_average(data, window_size)
    
    # Check the structure and values, accounting for floating point precision
    assert len(result) == len(data)
    for res_val, exp_val in zip(result, expected_result):
        if exp_val is None:
            assert res_val is None
        else:
            # Use pytest.approx for robust float comparison
            assert res_val == pytest.approx(exp_val)

def test_sma_window_larger_than_data():
    """
    Tests the case where the window size is larger than the data length,
    expecting all results to be None, based on doctest.
    """
    data = [10, 12, 15]
    window_size = 5
    expected_result = [None, None, None]
    
    result = simple_moving_average(data, window_size)
    
    assert result == expected_result

def test_sma_window_size_zero_raises_value_error():
    """
    Tests that passing a window_size of 0 raises a ValueError as specified in the doctest.
    """
    data = [10, 12, 15, 13, 14, 16, 18, 17, 19, 21]
    window_size = 0
    
    with pytest.raises(ValueError) as excinfo:
        simple_moving_average(data, window_size)
    
    assert "Window size must be a positive integer" in str(excinfo.value)

def test_sma_window_size_negative_raises_value_error():
    """
    Tests that passing a negative window_size raises a ValueError.
    """
    data = [10, 12, 15]
    window_size = -2
    
    with pytest.raises(ValueError) as excinfo:
        simple_moving_average(data, window_size)
    
    assert "Window size must be a positive integer" in str(excinfo.value)

def test_sma_window_size_one():
    """
    Tests the edge case where window_size is 1. The SMA should be the data itself.
    """
    data = [5.0, 10.0, 15.0]
    window_size = 1
    expected_result = [5.0, 10.0, 15.0]
    
    result = simple_moving_average(data, window_size)
    
    assert result == expected_result

def test_sma_with_float_data():
    """
    Tests the function with floating-point input data.
    """
    data = [1.0, 2.0, 3.0, 4.0, 5.0]
    window_size = 3
    # i=0: None
    # i=1: None
    # i=2: (1+2+3)/3 = 2.0
    # i=3: (2+3+4)/3 = 3.0
    # i=4: (3+4+5)/3 = 4.0
    expected_result = [None, None, 2.0, 3.0, 4.0]
    
    result = simple_moving_average(data, window_size)
    
    assert result == expected_result

def test_sma_data_with_duplicates():
    """
    Tests the function with input data containing duplicate values.
    """