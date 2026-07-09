import pytest
import numpy as np
from source_module import tangent_hyperbolic

def test_tangent_hyperbolic_from_doctest_case_1():
    """
    Tests tangent_hyperbolic with the input vector from the first doctest example.
    """
    input_vector = np.array([1, 5, 6, -0.67])
    expected_output = np.array([0.76159416, 0.9999092, 0.99998771, -0.58497988])
    result = tangent_hyperbolic(input_vector)
    
    # Use np.testing.assert_allclose for floating-point comparisons
    np.testing.assert_allclose(result, expected_output, rtol=1e-6)

def test_tangent_hyperbolic_from_doctest_case_2():
    """
    Tests tangent_hyperbolic with the input vector from the second doctest example.
    """
    input_vector = np.array([8, 10, 2, -0.98, 13])
    expected_output = np.array([0.99999977, 1.0, 0.96402758, -0.7530659, 1.0])
    result = tangent_hyperbolic(input_vector)
    
    # Use np.testing.assert_allclose for floating-point comparisons
    np.testing.assert_allclose(result, expected_output, rtol=1e-6)

def test_tangent_hyperbolic_with_zero_input():
    """
    Tests the function with an input vector of all zeros.
    tanh(0) should be 0.
    """
    input_vector = np.array([0.0, 0.0, 0.0])
    expected_output = np.array([0.0, 0.0, 0.0])
    result = tangent_hyperbolic(input_vector)
    np.testing.assert_allclose(result, expected_output)

def test_tangent_hyperbolic_with_positive_large_values():
    """
    Tests the function with large positive inputs, expecting values close to 1.
    """
    input_vector = np.array([100.0, 100.0])
    result = tangent_hyperbolic(input_vector)
    
    # Check if results are very close to 1.0
    assert np.allclose(result, np.array([1.0, 1.0]), atol=1e-5)

def test_tangent_hyperbolic_with_negative_large_values():
    """
    Tests the function with large negative inputs, expecting values close to -1.
    """
    input_vector = np.array([-100.0, -100.0])
    result = tangent_hyperbolic(input_vector)
    
    # Check if results are very close to -1.0
    assert np.allclose(result, np.array([-1.0, -1.0]), atol=1e-5)

def test_tangent_hyperbolic_with_mixed_values():
    """
    Tests the function with a mix of positive, negative, and small values.
    """
    input_vector = np.array([-1.0, 0.0, 1.0])
    # Expected values calculated manually:
    # tanh(-1) approx -0.7615
    # tanh(0) = 0
    # tanh(1) approx 0.7615
    
    result = tangent_hyperbolic(input_vector)
    
    expected_result = np.array([-0.76159416, 0.0, 0.76159416])
    np.testing.assert_allclose(result, expected_result, rtol=1e-5)

def test_tangent_hyperbolic_with_small_values():
    """
    Tests the function with very small inputs, where tanh(x) approx x.
    """
    small_val = 0.1
    input_vector = np.array([small_val, -small_val])
    
    result = tangent