import pytest
import numpy as np
from source_module import soboleva_modified_hyperbolic_tangent

def test_soboleva_modified_hyperbolic_tangent_doctest_case():
    """
    Tests the function against the known values provided in the doctest.
    """
    vector = np.array([5.4, -2.4, 6.3, -5.23, 3.27, 0.56])
    a_value = 0.2
    b_value = 0.4
    c_value = 0.6
    d_value = 0.8

    expected_result = np.array([
        0.11075085, -0.28236685, 0.07861169, -0.1180085, 0.22999056, 0.1566043
    ])

    result = soboleva_modified_hyperbolic_tangent(vector, a_value, b_value, c_value, d_value)

    # Use np.testing.assert_allclose for floating-point array comparisons
    np.testing.assert_allclose(result, expected_result, rtol=1e-6)
    assert isinstance(result, np.ndarray)

def test_soboleva_modified_hyperbolic_tangent_zero_vector():
    """
    Tests the function when the input vector is all zeros.
    If vector is [0, 0, ...]:
    Numerator = exp(0) - exp(0) = 1 - 1 = 0
    Denominator = exp(0) + exp(0) = 1 + 1 = 2
    Result should be [0, 0, ...] / 2 = [0, 0, ...]
    """
    vector = np.array([0.0, 0.0, 0.0])
    a_value = 1.0
    b_value = 1.0
    c_value = 1.0
    d_value = 1.0

    expected_result = np.array([0.0, 0.0, 0.0])
    result = soboleva_modified_hyperbolic_tangent(vector, a_value, b_value, c_value, d_value)

    np.testing.assert_allclose(result, expected_result)
    assert isinstance(result, np.ndarray)

def test_soboleva_modified_hyperbolic_tangent_negative_vector():
    """
    Tests the function with a vector containing negative values.
    """
    vector = np.array([-1.0, -2.0])
    a_value = 0.1
    b_value = 0.1
    c_value = 0.1
    d_value = 0.1

    # Manual calculation check for verification (optional, but good practice)
    # Numerator: exp(-0.1) - exp(2.0) approx 0.9048 - 7.389 = -6.4842
    # Denominator: exp(-0.1) + exp(2.0) approx 0.9048 + 7.389 = 8.2938
    # Result[0] approx -6.4842 / 8.2938 approx -0.781
    
    result = soboleva_modified_hyperbolic_tangent(vector, a_value, b_value, c_value, d_value)
    
    assert isinstance(result, np.ndarray)
    assert result.shape == (2,)
    # Check that the result is not trivially zero or NaN
    assert not np.isnan(result).any()

def test_soboleva_modified_hyperbolic_tangent_varying_parameters():
    """
    Tests the function with different, non-trivial parameters.
    """
    vector = np.array([1.0, 2.0])
    a_value = 1.5
    b_value = 0.5
    c_value = 0.1
    d_value = 0.9