import pytest
import numpy as np
from source_module import softplus

def test_softplus_known_case_1():
    """Tests softplus with the input array from the first doctest example."""
    input_vector = np.array([2.3, 0.6, -2, -3.8])
    expected_output = np.array([2.39554546, 1.03748795, 0.12692801, 0.02212422])
    result = softplus(input_vector)
    np.testing.assert_array_almost_equal(result, expected_output)

def test_softplus_known_case_2():
    """Tests softplus with the input array from the second doctest example."""
    input_vector = np.array([-9.2, -0.3, 0.45, -4.56])
    expected_output = np.array([1.01034298e-04, 5.54355244e-01, 9.43248946e-01, 1.04077103e-02])
    result = softplus(input_vector)
    np.testing.assert_array_almost_equal(result, expected_output)

def test_softplus_zero_input():
    """Tests softplus with an array of zeros."""
    input_vector = np.array([0.0, 0.0, 0.0])
    # softplus(0) = ln(1 + e^0) = ln(2) approx 0.693147
    expected_value = np.log(2)
    result = softplus(input_vector)
    expected_output = np.array([expected_value, expected_value, expected_value])
    np.testing.assert_array_almost_equal(result, expected_output)

def test_softplus_positive_inputs():
    """Tests softplus with purely positive inputs."""
    input_vector = np.array([1.0, 5.0])
    expected_output = np.log(1 + np.exp(1.0)), np.log(1 + np.exp(5.0))
    result = softplus(input_vector)
    assert isinstance(result, np.ndarray)
    assert len(result) == 2
    np.testing.assert_allclose(result, expected_output)

def test_softplus_negative_inputs():
    """Tests softplus with purely negative inputs."""
    input_vector = np.array([-1.0, -5.0])
    expected_output = np.log(1 + np.exp(-1.0)), np.log(1 + np.exp(-5.0))
    result = softplus(input_vector)
    assert isinstance(result, np.ndarray)
    assert len(result) == 2
    np.testing.assert_allclose(result, expected_output)

def test_softplus_mixed_inputs():
    """Tests softplus with a mix of positive, negative, and zero inputs."""
    input_vector = np.array([1.0, -1.0, 0.0])
    expected_output = np.log(1 + np.exp(1.0)), np.log(1 + np.exp(-1.0)), np.log(2)
    result = softplus(input_vector)
    assert isinstance(result, np.ndarray)
    assert len(result) == 3
    np.testing.assert_allclose(result, expected_output)