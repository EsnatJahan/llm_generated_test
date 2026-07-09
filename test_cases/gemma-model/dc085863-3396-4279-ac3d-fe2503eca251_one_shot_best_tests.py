import pytest
from source_module import simple_moving_average
from collections.abc import Sequence

def test_simple_moving_average_standard_case():
    """Test SMA calculation with a standard data set and window size."""
    data = [10, 12, 15, 13, 14, 16, 18, 17, 19, 21]
    window_size = 3
    expected_result = [None, None, 12.33, 13.33, 14.0, 14.33, 16.0, 17.0, 18.0, 19.0]
    result = simple_moving_average(data, window_size)
    
    # Check types and values, accounting for floating point precision
    assert isinstance(result, list)
    assert len(result) == len(data)
    
    for res_val, exp_val in zip(result, expected_result):
        if exp_val is None:
            assert res_val is None
        else:
            # Use pytest.approx for float comparisons
            assert result[result.index(res_val)] == pytest.approx(exp_val)

def test_simple_moving_average_window_size_larger_than_data():
    """Test case where window size is larger than the data length."""
    data = [10, 12, 15]
    window_size = 5
    expected_result = [None, None, None]
    result = simple_moving_average(data, window_size)
    assert result == expected_result

def test_simple_moving_average_window_size_zero_raises_value_error():
    """Test that passing window_size=0 raises a ValueError."""
    data = [10, 12, 15, 13]
    with pytest.raises(ValueError) as excinfo:
        simple_moving_average(data, 0)
    assert "Window size must be a positive integer" in str(excinfo.value)

def test_simple_moving_average_window_size_negative_raises_value_error():
    """Test that passing a negative window_size raises a ValueError."""
    data = [10, 12, 15, 13]
    with pytest.raises(ValueError) as excinfo:
        simple_moving_average(data, -2)
    assert "Window size must be a positive integer" in str(excinfo.value)

def test_simple_moving_average_window_size_one():
    """Test SMA calculation when window size is 1 (SMA should equal the data point)."""
    data = [5.0, 10.0, 15.0]
    window_size = 1
    expected_result = [5.0, 10.0, 15.0]
    result = simple_moving_average(data, window_size)
    assert result == expected_result

def test_simple_moving_average_empty_data():
    """Test behavior with empty input data."""
    data = []
    window_size = 3
    expected_result = []
    result = simple_moving_average(data, window_size)
    assert result == expected_result

def test_simple_moving_average_single_element_data():
    """Test behavior with a single element in the data."""
    data = [100.0]
    window_size = 1
    expected_result = [100.0]
    result = simple_moving_average(data, window_size)
    assert result == expected_result

def test_simple_moving_average_data_with_floats():
    """Test SMA calculation with floating point data."""
    data = [1.0, 2.0, 3.0, 4.0, 5.0]
    window_size = 3
    # Index 0, 1: None
    # Index 2: (1+2+3)/3 = 2.0
    # Index 3: (2+3+4)/3 = 3.0
    # Index 4: (3+4+5)/3 = 4.0
    expected_result = [None, None, 2.0, 3.0, 4.0]

# --- New tests from Iteration 2 ---
from collections.abc import Sequence
import pytest
from unittest.mock import patch
from source_module import simple_moving_average

def test_simple_moving_average_docstring_example_1():
    """
    Test the primary example provided in the docstring for a standard window size (3).
    This verifies the calculation logic and the final rounding/None handling.
    """
    data = [10, 12, 15, 13, 14, 16, 18, 17, 19, 21]
    window_size = 3
    expected = [None, None, 12.33, 13.33, 14.0, 14.33, 16.0, 17.0, 18.0, 19.0]
    
    result = simple_moving_average(data, window_size)
    
    # The docstring shows the expected output after applying the final list comprehension
    # We must compare the raw result against the expected raw result.
    assert result == expected

def test_simple_moving_average_docstring_example_2_window_larger_than_data():
    """
    Test the edge case where the window size is larger than the data length,
    which should result in all None values according to the docstring.
    """
    data = [10, 12, 15]
    window_size = 5
    expected = [None, None, None]
    
    result = simple_moving_average(data, window_size)
    assert result == expected

def test_simple_moving_average_window_size_one():
    """
    Test the boundary condition where window_size is 1. The SMA should just be the data itself.
    """
    data = [10.0, 20.0, 30.0]
    window_size = 1
    expected = [10.0, 20.0, 30.0]
    
    result = simple_moving_average(data, window_size)
    assert result == expected

def test_simple_moving_average_window_size_zero_raises_value_error():
    """
    Test that passing window_size=0 raises a ValueError as specified in the docstring.
    """
    data = [1, 2, 3]
    window_size = 0
    with pytest.raises(ValueError, match="Window size must be a positive integer"):
        simple_moving_average(data, window_size)

def test_simple_moving_average_window_size_negative_raises_value_error():
    """
    Test that passing a negative window_size raises a ValueError as specified in the docstring.
    """
    data = [1, 2, 3]
    window_size = -2
    with pytest.raises(ValueError, match="Window size must be a positive integer"):
        simple_moving_average(data, window_size)

def test_simple_moving_average_empty_data():
    """
    Test the edge case where the input data list is empty.
    The loop range(len(data)) will be empty, so an empty list should be returned.
    """
    data = []
    window_size = 3
    expected = []
    
    result = simple_moving_average(data, window_size)
    assert result == expected

def test_simple_moving_average_single_element_data():
    """
    Test the edge case where the input data contains only a single element.
    If window_size >= 1, the result should be [data[0]].
    """
    data = [50.0]
    window_size = 1
    expected = [50.0]
    
    result = simple_moving_average(data, window_size)
    assert result == expected

def test_simple_moving_average_window_size_equals_data_length():
    """
    Test the case where the window size equals the data length.
    Only the last element should have a calculated average.
    """
    data = [10, 20, 30]
    window_size = 3
    # i=0: None
    # i=1: None
    # i=2: window=[10, 20, 30], avg=20.0
    expected