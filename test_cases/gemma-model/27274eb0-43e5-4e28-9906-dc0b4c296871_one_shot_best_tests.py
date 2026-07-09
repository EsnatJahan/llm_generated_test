import pytest
import numpy as np
from source_module import sigmoid

def test_sigmoid_known_values_negative_and_positive():
    """Tests the sigmoid function with known values from doctests."""
    input_vector = np.array([-1.0, 1.0, 2.0])
    expected_output = np.array([0.26894142, 0.73105858, 0.88079708])
    result = sigmoid(input_vector)
    assert np.allclose(result, expected_output)
    assert isinstance(result, np.ndarray)

def test_sigmoid_zero_input():
    """Tests the sigmoid function when the input is zero."""
    input_vector = np.array([0.0])
    expected_output = np.array([0.5])
    result = sigmoid(input_vector)
    assert np.allclose(result, expected_output)
    assert isinstance(result, np.ndarray)

def test_sigmoid_large_positive_values():
    """Tests the sigmoid function with large positive inputs (should approach 1)."""
    # exp(-large_number) approaches 0, so 1 / (1 + 0) approaches 1
    input_vector = np.array([100.0, 1000.0])
    result = sigmoid(input_vector)
    
    # Check if results are close to 1
    assert np.allclose(result, np.array([1.0, 1.0]), atol=1e-6)
    assert isinstance(result, np.ndarray)

def test_sigmoid_large_negative_values():
    """Tests the sigmoid function with large negative inputs (should approach 0)."""
    # exp(-large_negative_number) = exp(large_positive_number) approaches infinity, 
    # so 1 / (1 + infinity) approaches 0
    input_vector = np.array([-100.0, -1000.0])
    result = sigmoid(input_vector)
    
    # Check if results are close to 0
    assert np.allclose(result, np.array([0.0, 0.0]), atol=1e-6)
    assert isinstance(result, np.ndarray)

def test_sigmoid_single_element_input():
    """Tests the sigmoid function with a single element input."""
    input_vector = np.array([5.0])
    result = sigmoid(input_vector)
    
    # Calculate expected value manually for verification: 1 / (1 + exp(-5))
    expected_value = 1 / (1 + np.exp(-5.0))
    assert np.isclose(result[0], expected_value)
    assert isinstance(result, np.ndarray)

def test_sigmoid_input_with_negatives_and_positives():
    """Tests the sigmoid function with a mix of negative and positive values."""
    input_vector = np.array([-2.0, 0.0, 2.0])
    result = sigmoid(input_vector)
    
    # Expected values calculation:
    # sigmoid(-2.0) = 1 / (1 + exp(2)) approx 0.1192
    # sigmoid(0.0) = 0.5
    # sigmoid(2.0) = 1 / (1 + exp(-2)) approx 0.8808
    
    expected_result = np.array([1 / (1 + np.exp(2)), 0.5, 1 / (1 + np.exp(-2))])
    assert np.allclose(result, expected_result)
    assert isinstance(result, np.ndarray)