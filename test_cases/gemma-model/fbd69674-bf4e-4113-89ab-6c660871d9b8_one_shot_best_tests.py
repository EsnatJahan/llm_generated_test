from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris
from sklearn.metrics import ConfusionMatrixDisplay
from matplotlib import pyplot
import pytest
import numpy as np
from xgboost import XGBClassifier
from source_module import data_handling, xgboost

def test_data_handling_single_sample():
    """Test data_handling with a single feature and single target."""
    input_data = {'data': '[5.1, 3.5, 1.4, 0.2]', 'target': ([0])}
    expected_features = '[5.1, 3.5, 1.4, 0.2]'
    expected_target = [0]
    result_features, result_target = data_handling(input_data)
    assert result_features == expected_features
    assert result_target == expected_target

def test_data_handling_multiple_samples():
    """Test data_handling with multiple features and multiple targets."""
    input_data = {
        'data': '[4.9, 3.0, 1.4, 0.2], [4.7, 3.2, 1.3, 0.2]',
        'target': ([0, 0])
    }
    expected_features = '[4.9, 3.0, 1.4, 0.2], [4.7, 3.2, 1.3, 0.2]'
    expected_target = [0, 0]
    result_features, result_target = data_handling(input_data)
    assert result_features == expected_features
    assert result_target == expected_target

def test_xgboost_classifier_instantiation():
    """Test that xgboost returns an initialized XGBClassifier instance with specific parameters."""
    features = np.array([[5.1, 3.6, 1.4, 0.2]])
    target = np.array([0])
    
    classifier = xgboost(features, target)
    
    # Check if the returned object is indeed an XGBClassifier
    assert isinstance(classifier, XGBClassifier)
    
    # Check for specific parameters mentioned in the docstring (as ground truth)
    assert classifier.base_score == 0.5
    assert classifier.booster == 'gbtree'
    assert classifier.n_estimators == 100
    assert classifier.random_state == 0

def test_xgboost_with_different_input_shape():
    """Test xgboost with a different feature shape (e.g., a single sample with multiple features)."""
    features = np.array([[1.0, 2.0, 3.0]])
    target = np.array([1])
    
    classifier = xgboost(features, target)
    
    assert isinstance(classifier, XGBClassifier)
    # Check that fit was called (implicitly tested by successful return, but we check structure)
    # We can't easily check internal state without accessing private attributes, 
    # so we rely on successful instantiation and fit execution.

def test_xgboost_with_multiple_targets():
    """Test xgboost with multiple target labels."""
    features = np.array([[1.0, 2.0]])
    target = np.array([0, 1])
    
    classifier = xgboost(features, target)
    
    assert isinstance(classifier, XGBClassifier)
    # Check that fit was called successfully

def test_xgboost_with_edge_case_features():
    """Test xgboost with features containing potentially problematic values (e.g., NaN, though XGBoost handles this)."""
    # XGBoost documentation suggests missing=nan is handled.
    features = np.array([[np.nan, 1.0, 2.0]])
    target = np.array([0])
    
    classifier = xgboost(features, target)
    
    assert isinstance(classifier, XGBClassifier)
    # Check that fit was called successfully

# --- New tests from Iteration 2 ---
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris
from sklearn.metrics import ConfusionMatrixDisplay
from matplotlib import pyplot
import pytest
from unittest.mock import patch
import numpy as np
from xgboost import XGBClassifier
from source_module import data_handling, xgboost

# FIX: Test data_handling with the exact values from the doctest for the first case.
def test_data_handling_exact_doctest_case():
    """Tests data_handling against the first doctest example."""
    data = {'data': '[5.1, 3.5, 1.4, 0.2]', 'target': [0]}
    expected = ('[5.1, 3.5, 1.4, 0.2]', [0])
    assert data_handling(data) == expected

# FIX: Test data_handling with the exact values from the second doctest example.
def test_data_handling_multiple_samples_doctest():
    """Tests data_handling against the second doctest example with multiple data points."""
    data = {
        'data': '[4.9, 3.0, 1.4, 0.2], [4.7, 3.2, 1.3, 0.2]',
        'target': [0, 0]
    }