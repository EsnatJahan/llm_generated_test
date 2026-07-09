from __future__ import annotations
import pytest
import numpy as np
from source_module import relu

def test_relu_with_negative_and_positive_values():
    """Tests the relu function with a mix of negative, zero, and positive numbers."""
    # Based on doctest: vec = np.array([-1, 0, 5]) -> array([0, 0, 5])
    input_vector = np.array([-1.0, 0.0, 5.0])
    expected_output = np.array([0.0, 0.0, 5.0])
    result = relu(input_vector)
    
    assert isinstance(result, np.ndarray)
    np.testing.assert_array_equal(result, expected_output)

def test_relu_with_all_positive_values():
    """Tests the relu function when all input values are positive."""
    input_vector = np.array([1.0, 2.5, 100.0])
    expected_output = np.array([1.0, 2.5, 100.0])
    result = relu(input_vector)
    
    assert isinstance(result, np.ndarray)
    np.testing.assert_array_equal(result, expected_output)

def test_relu_with_all_negative_values():
    """Tests the relu function when all input values are negative (should result in all zeros)."""
    input_vector = np.array([-5.0, -1.0, -0.001])
    expected_output = np.array([0.0, 0.0, 0.0])
    result = relu(input_vector)
    
    assert isinstance(result, np.ndarray)
    np.testing.assert_array_equal(result, expected_output)

def test_relu_with_only_zeroes():
    """Tests the relu function when all input values are zero."""
    input_vector = np.array([0.0, 0.0, 0.0])
    expected_output = np.array([0.0, 0.0, 0.0])
    result = relu(input_vector)
    
    assert isinstance(result, np.ndarray)
    np.testing.assert_array_equal(result, expected_output)

def test_relu_with_float_inputs():
    """Tests the relu function with floating-point numbers."""
    input_vector = np.array([-3.14, 0.5, -10.0])
    expected_output = np.array([0.0, 0.5, 0.0])
    result = relu(input_vector)
    
    assert isinstance(result, np.ndarray)
    np.testing.assert_array_equal(result, expected_output)

def test_relu_with_single_element_input():
    """Tests the relu function with a single element input."""
    input_vector = np.array([42.0])
    expected_output = np.array([42.0])
    result = relu(input_vector)
    
    assert isinstance(result, np.ndarray)
    np.testing.assert_array_equal(result, expected_output)

def test_relu_with_list_input_type():
    """Tests the relu function when a standard Python list is passed (numpy handles conversion)."""
    input_list = [-2, 1, -5]
    # When numpy processes a list, it converts it to an array.
    expected_output = np.array([0, 1, 0])
    result = relu(input_list)
    
    assert isinstance(result, np.ndarray)
    np.testing.assert_array_equal(result, expected_output)