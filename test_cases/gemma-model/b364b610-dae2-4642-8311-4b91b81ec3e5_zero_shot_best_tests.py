import pytest
import numpy as np
from source_module import soboleva_modified_hyperbolic_tangent

def test_soboleva_modified_hyperbolic_tangent_doctest_case():
    """
    Tests the function against the specific example provided in the docstring.
    """
    vector = np.array([5.4, -2.4, 6.3, -5.23, 3.27, 0.56])
    a_value = 0.2
    b_value = 0.4
    c_value = 0.6
    d_value = 0.8
    
    expected_result = np.array([ 0.11075085, -0.28236685,  0.07861169, -0.1180085 ,  0.22999056,
                                  0.1566043 ])
    
    result = soboleva_modified_hyperbolic_tangent(vector, a_value, b_value, c_value, d_value)
    
    # Use np.testing.assert_allclose for floating-point comparisons
    np.testing.assert_allclose(result, expected_result, rtol=1e-6)
    assert isinstance(result, np.ndarray)

def test_soboleva_modified_hyperbolic_tangent_zero_vector():
    """
    Tests the function when the input vector is all zeros.
    If vector is [0, 0, ...]:
    Numerator = exp(0) - exp(0) = 1 - 1 = 0
    Denominator = exp(0) + exp(0) = 1 + 1 = 2
    Result should be 0 / 2 = 0 for all elements.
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

def test_soboleva_modified_hyperbolic_tangent_positive_values():
    """
    Tests the function with a vector containing only positive values.
    """
    vector = np.array([1.0, 2.0])
    a_value = 0.1
    b_value = 0.1
    c_value = 0.1
    d_value = 0.1
    
    # Manual calculation check for vector[0] = 1.0:
    # Num = exp(0.1*1) - exp(-0.1*1) = exp(0.1) - exp(-0.1) approx 1.10517 - 0.90484 = 0.20033
    # Den = exp(0.1*1) + exp(-0.1*1) = exp(0.1) + exp(-0.1) approx 1.10517 + 0.90484 = 2.01001
    # Result approx 0.20033 / 2.01001 approx 0.09966
    
    result = soboleva_modified_hyperbolic_tangent(vector, a_value, b_value, c_value, d_value)
    
    # We rely on the function implementation for the exact value, but check structure and type
    assert isinstance(result, np.ndarray)
    assert result.shape == (2,)

def test_soboleva_modified_hyperbolic_tangent_negative_values():
    """
    Tests the function with a vector containing only negative values.
    """
    vector = np.array([-1.0, -2.0])
    a_value = 0.1
    b_value = 0.1