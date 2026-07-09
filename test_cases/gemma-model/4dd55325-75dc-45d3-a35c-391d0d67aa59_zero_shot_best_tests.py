from __future__ import annotations
import pytest
import numpy as np
from source_module import relu

def test_relu_with_negative_and_positive_numbers():
    """
    Tests the relu function with a mix of negative, zero, and positive numbers.
    Based on the doctest: relu(np.array([-1, 0, 5])) should be array([0, 0, 5]).
    """
    input_vector = np.array([-1.0, 0.0, 5.0])
    expected_output = np.array([0.0, 0.0, 5.0])
    result = relu(input_vector)
    assert np.array_equal(result, expected_output)

def test_relu_with_all_positive_numbers():
    """
    Tests the relu function when all input elements are positive.
    """
    input_vector = np.array([1.0, 2.5, 100.0])
    expected_output = np.array([1.0, 2.5, 100.0])
    result = relu(input_vector)
    assert np.array_equal(result, expected_output)

def test_relu_with_all_negative_numbers():
    """
    Tests the relu function when all input elements are negative.
    The result should be an array of zeros.
    """
    input_vector = np.array([-5.0, -1.0, -10.0])
    expected_output = np.array([0.0, 0.0, 0.0])
    result = relu(input_vector)
    assert np.array_equal(result, expected_output)

def test_relu_with_only_zeroes():
    """
    Tests the relu function when all input elements are zero.
    """
    input_vector = np.array([0.0, 0.0, 0.0])
    expected_output = np.array([0.0, 0.0, 0.0])
    result = relu(input_vector)
    assert np.array_equal(result, expected_output)

def test_relu_with_float_inputs():
    """
    Tests the relu function with floating-point numbers.
    """
    input_vector = np.array([-0.5, 1.23, -3.14])
    expected_output = np.array([0.0, 1.23, 0.0])
    result = relu(input_vector)
    assert np.allclose(result, expected_output)

def test_relu_with_single_element():
    """
    Tests the relu function with a single element input.
    """
    input_vector = np.array([42.0])
    expected_output = np.array([42.0])
    result = relu(input_vector)
    assert np.array_equal(result, expected_output)

def test_relu_with_list_input():
    """
    Tests the relu function when a standard Python list is passed (which numpy handles).
    """
    input_list = [-2, 1, 3]
    input_array = np.array(input_list)
    expected_output = np.array([0, 1, 3])
    result = relu(input_array)
    assert np.array_equal(result, expected_output)