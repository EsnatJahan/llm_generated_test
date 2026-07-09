import pytest
import numpy as np
from source_module import leaky_rectified_linear_unit

def test_leaky_relu_known_example_1():
    """Tests the LeakyReLU function with the first example provided in the documentation."""
    vector = np.array([2.3, 0.6, -2, -3.8])
    alpha = 0.3
    expected = np.array([2.3, 0.6, -0.6, -1.14])
    result = leaky_rectified_linear_unit(vector=vector, alpha=alpha)
    np.testing.assert_array_almost_equal(result, expected)

def test_leaky_relu_known_example_2():
    """Tests the LeakyReLU function with the second example provided in the documentation."""
    vector = np.array([-9.2, -0.3, 0.45, -4.56])
    alpha = 0.067
    expected = np.array([-0.6164, -0.0201, 0.45, -0.30552])
    result = leaky_rectified_linear_unit(vector=vector, alpha=alpha)
    np.testing.assert_array_almost_equal(result, expected)

def test_leaky_relu_positive_inputs():
    """Tests the case where all inputs are positive (should return the input vector unchanged)."""
    vector = np.array([1.0, 5.0, 100.0])
    alpha = 0.1
    expected = np.array([1.0, 5.0, 100.0])
    result = leaky_rectified_linear_unit(vector=vector, alpha=alpha)
    np.testing.assert_array_almost_equal(result, expected)

def test_leaky_relu_negative_inputs_with_alpha():
    """Tests the case where all inputs are negative (should apply alpha * x)."""
    vector = np.array([-1.0, -5.0, -100.0])
    alpha = 0.5
    expected = np.array([-0.5, -2.5, -50.0])
    result = leaky_rectified_linear_unit(vector=vector, alpha=alpha)
    np.testing.assert_array_almost_equal(result, expected)

def test_leaky_relu_mixed_inputs():
    """Tests a mix of positive, negative, and zero inputs."""
    vector = np.array([1.0, -2.0, 0.0, 3.0, -4.0])
    alpha = 0.1
    # Expected: [1.0, 0.1*(-2.0), 0.1*0.0, 3.0, 0.1*(-4.0)]
    expected = np.array([1.0, -0.2, 0.0, 3.0, -0.4])
    result = leaky_rectified_linear_unit(vector=vector, alpha=alpha)
    np.testing.assert_array_almost_equal(result, expected)

def test_leaky_relu_zero_input():
    """Tests the behavior when the input vector contains zero."""
    vector = np.array([0.0, 5.0, -5.0])
    alpha = 0.2
    # Expected: [0.0, 5.0, 0.2 * (-5.0)] = [0.0, 5.0, -1.0]
    expected = np.array([0.0, 5.0, -1.0])
    result = leaky_rectified_linear_unit(vector=vector, alpha=alpha)
    np.testing.assert_array_almost_equal(result, expected)