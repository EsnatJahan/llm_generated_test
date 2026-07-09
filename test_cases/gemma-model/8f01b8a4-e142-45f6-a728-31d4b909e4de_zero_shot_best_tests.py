import pytest
import numpy as np
from source_module import binary_step

def test_binary_step_from_doctest():
    """
    Tests the binary_step function using the example provided in the docstring.
    """
    vector = np.array([-1.2, 0, 2, 1.45, -3.7, 0.3])
    expected_output = np.array([0, 1, 1, 1, 0, 1])
    result = binary_step(vector)
    assert np.array_equal(result, expected_output)

def test_binary_step_all_negative():
    """
    Tests the case where all elements in the input vector are negative.
    Expected output should be all zeros.
    """
    vector = np.array([-1.0, -5.5, -0.001])
    expected_output = np.array([0, 0, 0])
    result = binary_step(vector)
    assert np.array_equal(result, expected_output)

def test_binary_step_all_positive():
    """
    Tests the case where all elements in the input vector are positive.
    Expected output should be all ones.
    """
    vector = np.array([0.1, 5.0, 100.0])
    expected_output = np.array([1, 1, 1])
    result = binary_step(vector)
    assert np.array_equal(result, expected_output)

def test_binary_step_mixed_positive_negative():
    """
    Tests a mixed vector containing positive, negative, and zero values.
    """
    vector = np.array([-2.0, 0.0, 1.0, -0.001, 5.0])
    # -2.0 -> 0
    # 0.0 -> 1
    # 1.0 -> 1
    # -0.001 -> 0
    # 5.0 -> 1
    expected_output = np.array([0, 1, 1, 0, 1])
    result = binary_step(vector)
    assert np.array_equal(result, expected_output)

def test_binary_step_zero_boundary():
    """
    Tests the boundary condition where the input vector contains only zeros.
    Zero should map to 1 according to the condition (vector >= 0).
    """
    vector = np.array([0, 0, 0])
    expected_output = np.array([1, 1, 1])
    result = binary_step(vector)
    assert np.array_equal(result, expected_output)

def test_binary_step_float_precision():
    """
    Tests handling of floating-point numbers near zero and positive values.
    """
    vector = np.array([-1e-9, 1e-9, 0.0, 1.0])
    # -1e-9 < 0 -> 0
    # 1e-9 >= 0 -> 1
    # 0.0 >= 0 -> 1
    # 1.0 >= 0 -> 1
    expected_output = np.array([0, 1, 1, 1])
    result = binary_step(vector)
    assert np.array_equal(result, expected_output)

def test_binary_step_empty_vector():
    """
    Tests the behavior when an empty numpy array is passed.
    """
    vector = np.array([])
    expected_output = np.array([])
    result = binary_step(vector)
    assert np.array_equal(result, expected_output)