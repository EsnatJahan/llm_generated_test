from sklearn.model_selection import train_test_split
from heapq import nsmallest
from sklearn import datasets
from collections import Counter
import pytest
import numpy as np
from source_module import KNN

class TestKNN:
    """Tests for the KNN class."""

    def test_euclidean_distance_basic_case(self):
        """Test Euclidean distance calculation for a simple case."""
        a = np.array([0, 0])
        b = np.array([3, 4])
        expected_distance = 5.0
        result = KNN._euclidean_distance(a, b)
        assert result == expected_distance

    def test_euclidean_distance_3d_case(self):
        """Test Euclidean distance calculation for a 3D case."""
        a = np.array([1, 2, 3])
        b = np.array([1, 8, 11])
        expected_distance = 10.0
        result = KNN._euclidean_distance(a, b)
        assert result == expected_distance

    def test_euclidean_distance_zero_distance(self):
        """Test Euclidean distance when points are identical (distance should be 0)."""
        a = np.array([5.0, -2.0])
        b = np.array([5.0, -2.0])
        expected_distance = 0.0
        result = KNN._euclidean_distance(a, b)
        assert result == expected_distance

    def test_euclidean_distance_negative_coordinates(self):
        """Test Euclidean distance calculation with negative coordinates."""
        a = np.array([-1, -1])
        b = np.array([2, 3])
        # Distance = sqrt((2 - (-1))^2 + (3 - (-1))^2) = sqrt(3^2 + 4^2) = sqrt(9 + 16) = 5.0
        expected_distance = 5.0
        result = KNN._euclidean_distance(a, b)
        assert result == expected_distance

    def test_knn_initialization(self):
        """Test the initialization of the KNN class."""
        train_X = np.array([[1.0, 1.0], [2.0, 2.0]])
        train_y = np.array([0, 1])
        classes = ['Cat', 'Dog']
        knn = KNN(train_X, train_y, classes)

        # Check if internal data structure is set up (implicitly checked by subsequent calls)
        assert knn.data is not None
        assert knn.labels == classes

    def test_classify_known_doctest_case(self):
        """Test the classification method using the example provided in the docstring."""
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

    def test_classify_simple_majority_vote(self):
        """Test classification where the majority vote is clear."""
        # Data: (0,0)->0, (10,10)->1. Point near (0,0) should be 0.
        train_X = np.array([[0.0, 0.0], [10.0, 10.0]])
        train_y = np.array([0, 1])
        classes = ['Class0', 'Class1']
        knn = KNN(train_X, train_y, classes)
        
        # Point very close to (0,0)
        point_near_0 = np.array([0.1, 0.1])
        result_near_0 = knn.classify(point_near_0)
        assert result_near_0 == 'Class0'

        # Point very close to (10,10)
        point_near_1 = np.array([9.9, 10.1])