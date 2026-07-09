import pytest
import numpy as np
from source_module import sigmoid

def test_sigmoid_from_doctest_negative_and_positive_values():
    """
    Tests the sigmoid function with a mix of negative, zero, and positive inputs,
    verifying against the values provided in the doctest.
    """
    input_vector = np.array([-1.0, 1.0, 2.0])
    expected_output = np.array([0.26894142, 0.73105858, 0.88079708])
    result = sigmoid(input_vector)
    
    # Use np.testing.assert_allclose for floating-point comparisons
    np.testing.assert_allclose(result, expected_output, rtol=1e-6)

def test_sigmoid_at_zero():
    """
    Tests the sigmoid function when the input vector contains zero,
    verifying the result is 0.5.
    """
    input_vector = np.array([0.0])
    expected_output = np.array([0.5])
    result = sigmoid(input_vector)
    
    np.testing.assert_allclose(result, expected_output)

def test_sigmoid_with_only_negative_values():
    """
    Tests the sigmoid function with only negative inputs, checking boundary behavior.
    """
    input_vector = np.array([-5.0, -1.0])
    # Expected calculation: 1/(1+exp(5)) approx 0.00669, 1/(1+exp(1)) approx 0.2689
    expected_output = np.array([1 / (1 + np.exp(5.0)), 1 / (1 + np.exp(1.0))])
    result = sigmoid(input_vector)
    
    np.testing.assert_allclose(result, expected_output, rtol=1e-6)

def test_sigmoid_with_only_positive_values():
    """
    Tests the sigmoid function with only positive inputs, checking boundary behavior.
    """
    input_vector = np.array([5.0, 10.0])
    # Expected calculation: 1/(1+exp(-5)) approx 0.9933, 1/(1+exp(-10)) approx 0.99995
    expected_output = np.array([1 / (1 + np.exp(-5.0)), 1 / (1 + np.exp(-10.0))])
    result = sigmoid(input_vector)
    
    np.testing.assert_allclose(result, expected_output, rtol=1e-6)

def test_sigmoid_with_large_positive_values():
    """
    Tests the sigmoid function with very large positive inputs, expecting output close to 1.
    """
    input_vector = np.array([20.0, 30.0])
    result = sigmoid(input_vector)
    
    # Check if results are very close to 1
    assert np.all(result > 0.9999)

def test_sigmoid_with_large_negative_values():
    """
    Tests the sigmoid function with very large negative inputs, expecting output close to 0.
    """
    input_vector = np.array([-20.0, -30.0])
    result = sigmoid(input_vector)
    
    # Check if results are very close to 0
    assert np.all(result < 0.0001)