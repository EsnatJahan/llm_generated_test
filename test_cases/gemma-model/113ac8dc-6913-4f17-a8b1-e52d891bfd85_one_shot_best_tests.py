from scipy.linalg import eigh
import logging
import pytest
import numpy as np
from source_module import column_reshape, covariance_within_classes, covariance_between_classes, principal_component_analysis, linear_discriminant_analysis

def test_column_reshape_basic():
    """Test column_reshape with a simple 1D array."""
    input_array = np.array([1, 2, 3])
    expected = np.array([[1], [2], [3]])
    result = column_reshape(input_array)
    assert np.array_equal(result, expected)
    assert result.shape == (3, 1)

def test_column_reshape_single_element():
    """Test column_reshape with a single element array."""
    input_array = np.array([5])
    expected = np.array([[5]])
    result = column_reshape(input_array)
    assert np.array_equal(result, expected)
    assert result.shape == (1, 1)

def test_column_reshape_empty_array():
    """Test column_reshape with an empty array."""
    input_array = np.array([])
    expected = np.empty((0, 1))
    result = column_reshape(input_array)
    assert np.array_equal(result, expected)
    assert result.shape == (0, 1)

def test_covariance_within_classes_doc_test():
    """Test covariance_within_classes using the provided doctest example."""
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
    # Data for class 0: [[1, 2], [3, 4]]. Mean: [2, 3]. Centered: [[-1, -1], [1, 1]]
    # Covariance sum = [[2, 2], [2, 2]]
    # Result = [[2, 2], [2, 2]] / 2 = [[1, 1], [1, 1]]
    expected = np.array([[1.0, 1.0], [1.0, 1.0]])
    result = covariance_within_classes(features, labels, classes)
    assert np.allclose(result, expected)

def test_covariance_between_classes_doc_test():
    """Test covariance_between_classes using the provided doctest example."""
    features = np.array([[9, 2, 3], [4, 3, 6], [1, 8, 9]])
    labels = np.array([0, 1, 0])
    classes = 2
    expected = np.array([[ 3.55555556,  1.77777778, -2.66666667],
                         [ 1.77777778,  0.88888889, -1.33333333],
                         [-2.66666667, -1.33333333,  2.        ]])
    result = covariance_between_classes(features, labels, classes)
    assert np.allclose(result, expected, atol=1e-6)