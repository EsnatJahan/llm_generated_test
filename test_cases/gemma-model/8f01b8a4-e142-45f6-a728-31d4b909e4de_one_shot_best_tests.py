import pytest
import numpy as np
from source_module import binary_step

def test_binary_step_from_doctest():
    """Tests the function against the example provided in the docstring."""
    vector = np.array([-1.2, 0, 2, 1.45, -3.7, 0.3])
    expected = np.array([0, 1, 1, 1, 0, 1])
    result = binary_step(vector)
    assert np.array_equal(result, expected)

def test_binary_step_all_negative():
    """Tests the case where all elements in the input vector are negative."""
    vector = np.array([-1.0, -5.5, -0.1])
    expected = np.array([0, 0, 0])
    result = binary_step(vector)
    assert np.array_equal(result, expected)

def test_binary_step_all_positive():
    """Tests the case where all elements in the input vector are positive."""
    vector = np.array([0.1, 5.0, 100.0])
    expected = np.array([1, 1, 1])
    result = binary_step(vector)
    assert np.array_equal(result, expected)

def test_binary_step_mixed_zero_and_positive():
    """Tests a vector containing zeros and positive numbers."""
    vector = np.array([-1, 0, 5, -0.001, 10])
    expected = np.array([0, 1, 1, 0, 1])
    result = binary_step(vector)
    assert np.array_equal(result, expected)

def test_binary_step_mixed_negative_and_zero():
    """Tests a vector containing negative numbers and zeros."""
    vector = np.array([-2.0, 0.0, -0.001, 1.0])
    expected = np.array([0, 1, 0, 1])
    result = binary_step(vector)
    assert np.array_equal(result, expected)

def test_binary_step_zero_vector():
    """Tests the case where the input vector consists only of zeros."""
    vector = np.array([0.0, 0.0, 0.0])
    expected = np.array([1, 1, 1])
    result = binary_step(vector)
    assert np.array_equal(result, expected)

def test_binary_step_empty_vector():
    """Tests the behavior with an empty numpy array input."""
    vector = np.array([])
    expected = np.array([])
    result = binary_step(vector)
    assert np.array_equal(result, expected)

def test_binary_step_float_boundary_case():
    """Tests boundary conditions around zero (positive vs zero)."""
    vector = np.array([1e-9, -1e-9, 0.0])
    # 1e-9 >= 0 -> 1
    # -1e-9 < 0 -> 0
    # 0.0 >= 0 -> 1
    expected = np.array([1, 0, 1])
    result = binary_step(vector)
    assert np.array_equal(result, expected)