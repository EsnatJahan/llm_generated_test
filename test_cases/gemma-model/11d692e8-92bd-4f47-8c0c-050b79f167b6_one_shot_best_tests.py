import pytest
import numpy as np
from source_module import tangent_hyperbolic

def test_tangent_hyperbolic_known_case_1():
    """Tests tangent_hyperbolic with the input vector [1, 5, 6, -0.67] against known values."""
    input_vector = np.array([1, 5, 6, -0.67])
    expected_output = np.array([ 0.76159416,  0.9999092 ,  0.99998771, -0.58497988])
    result = tangent_hyperbolic(input_vector)
    np.testing.assert_array_almost_equal(result, expected_output)

def test_tangent_hyperbolic_known_case_2():
    """Tests tangent_hyperbolic with the input vector [8, 10, 2, -0.98, 13] against known values."""
    input_vector = np.array([8, 10, 2, -0.98, 13])
    expected_output = np.array([ 0.99999977,  1.        ,  0.96402758, -0.7530659 ,  1.        ])
    result = tangent_hyperbolic(input_vector)
    np.testing.assert_array_almost_equal(result, expected_output)

def test_tangent_hyperbolic_zero_input():
    """Tests tangent_hyperbolic with a vector of zeros."""
    input_vector = np.array([0.0, 0.0, 0.0])
    # Calculation check: (2 / (1 + exp(0))) - 1 = (2 / 2) - 1 = 1 - 1 = 0
    expected_output = np.array([0.0, 0.0, 0.0])
    result = tangent_hyperbolic(input_vector)
    np.testing.assert_array_almost_equal(result, expected_output)

def test_tangent_hyperbolic_large_positive_values():
    """Tests tangent_hyperbolic with large positive inputs, expecting values close to 1."""
    input_vector = np.array([100.0, 1000.0])
    result = tangent_hyperbolic(input_vector)
    # For large x, tanh(x) approaches 1.
    assert np.allclose(result, np.array([1.0, 1.0]), atol=1e-5)

def test_tangent_hyperbolic_large_negative_values():
    """Tests tangent_hyperbolic with large negative inputs, expecting values close to -1."""
    input_vector = np.array([-100.0, -1000.0])
    result = tangent_hyperbolic(input_vector)
    # For large negative x, tanh(x) approaches -1.
    assert np.allclose(result, np.array([-1.0, -1.0]), atol=1e-5)

def test_tangent_hyperbolic_mixed_values():
    """Tests tangent_hyperbolic with a mix of positive, negative, and zero values."""
    input_vector = np.array([-2.0, 0.0, 2.0])
    # tanh(0) = 0
    # tanh(2) approx 0.964
    # tanh(-2) approx -0.964
    result = tangent_hyperbolic(input_vector)
    
    # Expected calculation check:
    # For x=0: (2 / (1 + exp(0))) - 1 = 0
    # For x=2: (2 / (1 + exp(-4))) - 1 approx 0.96402758
    # For x=-2: (2 / (1 + exp(4))) - 1 approx -0.96402758
    expected_output = np.array([-0.96402758, 0.0, 0.96402758])
    np.testing.assert_array_almost_equal(result, expected_output, decimal=6)