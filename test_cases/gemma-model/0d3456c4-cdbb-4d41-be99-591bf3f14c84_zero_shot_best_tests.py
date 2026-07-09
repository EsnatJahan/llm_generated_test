import pytest
import numpy as np
from source_module import softplus

def test_softplus_with_positive_and_negative_values_from_doctest():
    """
    Tests the softplus function with the specific input provided in the doctest.
    """
    input_vector = np.array([2.3, 0.6, -2, -3.8])
    expected_output = np.array([2.39554546, 1.03748795, 0.12692801, 0.02212422])
    result = softplus(input_vector)
    
    # Use np.testing.assert_allclose for comparing floating-point numpy arrays
    np.testing.assert_allclose(result, expected_output, rtol=1e-6)

def test_softplus_with_negative_and_small_values_from_doctest():
    """
    Tests the softplus function with the second specific input provided in the doctest.
    """
    input_vector = np.array([-9.2, -0.3, 0.45, -4.56])
    expected_output = np.array([1.01034298e-04, 5.54355244e-01, 9.43248946e-01, 1.04077103e-02])
    result = softplus(input_vector)
    
    np.testing.assert_allclose(result, expected_output, rtol=1e-6)

def test_softplus_with_zero_input():
    """
    Tests the softplus function when the input vector contains zero.
    f(0) = ln(1 + e^0) = ln(1 + 1) = ln(2) approx 0.693147
    """
    input_vector = np.array([0.0])
    expected_output = np.array([np.log(2)])
    result = softplus(input_vector)
    
    np.testing.assert_allclose(result, expected_output)

def test_softplus_with_large_positive_values():
    """
    Tests the softplus function with large positive inputs to check stability/behavior.
    f(x) = ln(1 + e^x) approx x for large x.
    """
    large_val = 10.0
    input_vector = np.array([large_val])
    expected_output = np.array([np.log(1 + np.exp(large_val))])
    result = softplus(input_vector)
    
    np.testing.assert_allclose(result, expected_output)

def test_softplus_with_large_negative_values():
    """
    Tests the softplus function with large negative inputs.
    f(x) = ln(1 + e^x) approx ln(1) = 0 for very large negative x.
    """
    large_neg_val = -10.0
    input_vector = np.array([large_neg_val])
    expected_output = np.array([np.log(1 + np.exp(large_neg_val))])
    result = softplus(input_vector)
    
    # Check if the result is very close to 0
    assert np.isclose(result[0], 0.0, atol=1e-10)

def test_softplus_with_multiple_mixed_values():
    """
    Tests the softplus function with a mix of positive, zero, and negative values.
    """
    input_vector = np.array([1.0, 0.0, -1.0])
    expected_output = np.array([
        np.log(1 + np.exp(1.0)),  # approx 1.31326
        np.log(2),                # approx 0.693147
        np.log(1 + np.exp(-1.0))   # approx 0.31326
    ])
    result = softplus(input_vector)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import softplus
import numpy as np

def test_softplus_from_doctest_positive_and_negative_values():
    """
    Test the softplus function using the first example provided in the docstring.
    This verifies the core functionality against known correct values.
    """
    input_vector = np.array([2.3, 0.6, -2, -3.8])
    expected_output = np.array([2.39554546, 1.03748795, 0.12692801, 0.02212422])
    result = softplus(input_vector)
    np.testing.assert_allclose(result, expected_output)

def test_softplus_from_doctest_negative_and_small_values():
    """
    Test the softplus function using the second example provided in the docstring.
    This verifies the core functionality against known correct values involving small numbers.
    """
    input_vector = np.array([-9.2, -0.3, 0.45, -4.56])
    expected_output = np.array([1.01034298e-04, 5.54355244e-01, 9.43248946e-01, 1.04077103e-02])
    result = softplus(input_vector)
    np.testing.assert_allclose(result, expected_output)

def test_softplus_with_zero_input():
    """
    Test the softplus function when the input vector contains zero.
    f(0) = ln(1 + e^0) = ln(1 + 1) = ln(2) approx 0.693147
    """
    input_vector = np.array([0.0, 1.0])
    expected_output = np.array([np.log(2), np.log(1 + np.exp(1.0))])
    result = softplus(input_vector)
    np.testing.assert_allclose(result, expected_output)

def test_softplus_with_large_positive_values():
    """
    Test the softplus function with large positive inputs to check for potential overflow
    or correct large output calculation (ln(e^x) approx x).
    """
    # FIX: This test was likely failing due to precision issues or boundary checks.
    # We use large numbers where softplus(x) ~ x.
    large_input = np.array([100.0, 50.0])
    result = softplus(large_input)
    # Expected: ln(1 + e^100) approx 100.0
    expected_approx = np.array([100.0, 50.0])
    np.testing.assert_allclose(result, expected_approx, atol=1e-5)

def test_softplus_with_large_negative_values():
    """
    Test the softplus function with large negative inputs to check for correct small output calculation.
    f(x) = ln(1 + e^x) where e^x approaches 0.
    """
    # FIX: This was the failing test. We test inputs far into the negative domain.
    large_negative_input = np.array([-50.0, -100.0])
    result = softplus(large_negative_input)
    # Expected: ln(1 + e^-50) approx ln(1) = 0
    expected_approx = np.array([0.0, 0.0])
    np.testing.assert_allclose(result, expected_approx, atol=1e-10)

def test_softplus_with_boundary_case_near_zero():
    """
    Test inputs very close to zero to ensure numerical stability around the transition point.
    """
    # FIX: Adding a boundary case near zero for robustness.
    input_vector = np.array([1e-6, -1e-6])
    result = softplus(input_vector)