from sklearn.model_selection import train_test_split
from heapq import nsmallest
from sklearn import datasets
from collections import Counter
import pytest
import numpy as np
from source_module import KNN

@pytest.fixture
def sample_train_data():
    """Fixture providing sample training data and labels for KNN initialization."""
    train_X = np.array([
        [0, 0], [1, 0], [0, 1], [0.5, 0.5], [3, 3], [2, 3], [3, 2]
    ])
    train_y = np.array([0, 0, 0, 0, 1, 1, 1])
    classes = ['A', 'B']
    return train_X, train_y, classes

def test_euclidean_distance_known_case_1():
    """Test Euclidean distance calculation based on known documentation value 1."""
    a = np.array([0, 0])
    b = np.array([3, 4])
    expected_distance = 5.0
    assert KNN._euclidean_distance(a, b) == expected_distance

def test_euclidean_distance_known_case_2():
    """Test Euclidean distance calculation based on known documentation value 2."""
    a = np.array([1, 2, 3])
    b = np.array([1, 8, 11])
    expected_distance = 10.0
    assert KNN._euclidean_distance(a, b) == expected_distance

def test_euclidean_distance_general_case():
    """Test Euclidean distance calculation for a general case."""
    a = np.array([1.0, 1.0])
    b = np.array([4.0, 5.0])
    # sqrt((4-1)^2 + (5-1)^2) = sqrt(3^2 + 4^2) = sqrt(9 + 16) = sqrt(25) = 5.0
    expected_distance = 5.0
    assert KNN._euclidean_distance(a, b) == expected_distance

def test_euclidean_distance_zero_distance():
    """Test that the distance between a point and itself is zero."""
    point = np.array([5.0, -2.0])
    assert KNN._euclidean_distance(point, point) == 0.0

def test_knn_initialization():
    """Test the __init__ method correctly stores training data and labels."""
    train_X = np.array([[1.0, 1.0], [2.0, 2.0]])
    train_y = np.array([0, 1])
    classes = ['X', 'Y']
    knn = KNN(train_X, train_y, classes)

    # Check if data is stored (checking internal structure via zip)
    assert len(knn.data) == 2
    # Check if labels are stored
    assert knn.labels == classes

def test_classify_known_doctest_case():
    """Test classify method using the exact example provided in the docstring."""
    train_X = np.array(
        [[0, 0], [1, 0], [0, 1], [0.5, 0.5], [3, 3], [2, 3], [3, 2]]
    )
    train_y = np.array([0, 0, 0, 0, 1, 1, 1])
    classes = ['A', 'B']
    knn = KNN(train_X, train_y, classes)
    point = np.array([1.2, 1.2])
    expected_result = 'A'
    
    result = knn.classify(point)
    assert result == expected_result

def test_classify_k_value_effect():
    """Test that changing k affects the classification result (if possible)."""
    train_X = np.array([
        [0, 0], [10, 10],  # Class 0
        [1, 1], [2, 2]     # Class 1
    ])
    train_y = np.array([0, 0, 1, 1])
    classes = ['C0', 'C1']
    knn = KNN(train_X, train_y, classes)

    # Test with k=1 (should pick the nearest neighbor)