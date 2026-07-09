from scipy.linalg import eigh
import logging
import pytest
import numpy as np
from source_module import column_reshape, covariance_within_classes, covariance_between_classes, principal_component_analysis, linear_discriminant_analysis

def test_column_reshape_basic():
    """Test column_reshape with a simple 1D array."""
    input_array = np.array([1, 2, 3])
    expected_output = np.array([[1], [2], [3]])
    result = column_reshape(input_array)
    assert np.array_equal(result, expected_output)
    assert result.shape == (3, 1)

def test_column_reshape_single_element():
    """Test column_reshape with a single element array."""
    input_array = np.array([5])
    expected_output = np.array([[5]])
    result = column_reshape(input_array)
    assert np.array_equal(result, expected_output)
    assert result.shape == (1, 1)

def test_column_reshape_empty_array():
    """Test column_reshape with an empty array."""
    input_array = np.array([])
    expected_output = np.empty((0, 1))
    result = column_reshape(input_array)
    assert np.array_equal(result, expected_output)
    assert result.shape == (0, 1)

def test_covariance_within_classes_doc_example():
    """Test covariance_within_classes using the example from the docstring."""
    features = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    labels = np.array([0, 1, 0])
    classes = 2
    expected = np.array([[0.66666667, 0.66666667, 0.66666667],
                         [0.66666667, 0.66666667, 0.66666667],
                         [0.66666667, 0.66666667, 0.66666667]])
    result = covariance_within_classes(features, labels, classes)
    # Use allclose for floating point comparisons
    assert np.allclose(result, expected, atol=1e-6)

def test_covariance_within_classes_single_class():
    """Test covariance_within_classes when only one class is present."""
    features = np.array([[1, 2], [3, 4]])
    labels = np.array([0, 0])
    classes = 1
    # Data for class 0: [[1, 2], [3, 4]]. Mean = [2, 3]. Centered: [[-1, -1], [1, 1]]
    # Covariance sum = (-1*-1 + 1*1) + (-1*-1 + 1*1) = 2 + 2 = 4
    # Result = 4 / features.shape[1] = 4 / 2 = 2.0
    expected = np.array([[2.0], [2.0]])
    result = covariance_within_classes(features, labels, classes)
    assert np.allclose(result, expected)

def test_covariance_within_classes_multiple_classes_different_size():
    """Test covariance_within_classes with multiple classes and different sample sizes."""
    features = np.array([[1, 10], [2, 20], [3, 100], [4, 40]])
    labels = np.array([0, 0, 1, 1])
    classes = 2
    # Class 0: [[1, 10], [2, 20]]. Mean = [1.5, 15]. Centered: [[-0.5, -5], [0.5, 5]]
    # Cov0 = (-0.5*-0.5 + 0.5*0.5) + (-5*-5 + 5*5) = (0.25 + 0.25) + (25 + 25) = 0.5 + 50 = 50.5
    # Class 1: [[3