from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris
from sklearn.metrics import ConfusionMatrixDisplay
from matplotlib import pyplot
import pytest
import numpy as np
from xgboost import XGBClassifier

from source_module import data_handling, xgboost

def test_data_handling_single_sample():
    """
    Tests data_handling with a single feature and target sample, based on doctest.
    """
    input_data = {'data': '[5.1, 3.5, 1.4, 0.2]', 'target': [0]}
    expected_features = '[5.1, 3.5, 1.4, 0.2]'
    expected_target = [0]
    result_features, result_target = data_handling(input_data)
    assert result_features == expected_features
    assert result_target == expected_target

def test_data_handling_multiple_samples():
    """
    Tests data_handling with multiple feature samples and multiple target samples, based on doctest.
    """
    input_data = {
        'data': '[4.9, 3.0, 1.4, 0.2], [4.7, 3.2, 1.3, 0.2]',
        'target': [0, 0]
    }
    expected_features = '[4.9, 3.0, 1.4, 0.2], [4.7, 3.2, 1.3, 0.2]'
    expected_target = [0, 0]
    result_features, result_target = data_handling(input_data)
    assert result_features == expected_features
    assert result_target == expected_target

def test_xgboost_returns_classifier_instance():
    """
    Tests that the xgboost function returns an instance of XGBClassifier after fitting.
    """
    # Create dummy features and target
    features = np.array([[1.0, 2.0], [3.0, 4.0]])
    target = np.array([0, 1])

    classifier = xgboost(features, target)

    assert isinstance(classifier, XGBClassifier)

def test_xgboost_with_single_sample_and_target():
    """
    Tests xgboost with a single feature sample and a single target, based on the known correct value.
    """
    features = np.array([[5.1, 3.6, 1.4, 0.2]])
    target = np.array([0])

    classifier = xgboost(features, target)

    # Based on the documentation, we check for specific initialization parameters
    expected_classifier = XGBClassifier(base_score=0.5, booster='gbtree', callbacks=None,
                                         colsample_bylevel=1, colsample_bynode=1, colsample_bytree=1,
                                         early_stopping_rounds=None, enable_categorical=False,
                                         eval_metric=None, gamma=0, gpu_id=-1, grow_policy='depthwise',
                                         importance_type=None, interaction_constraints='',
                                         learning_rate=0.300000012, max_bin=256, max_cat_to_onehot=4,
                                         max_delta_step=0, max_depth=6, max_leaves=0, min_child_weight=1,
                                         missing=np.nan, monotone_constraints='()', n_estimators=100,
                                         n_jobs=0, num_parallel_tree=1, predictor='auto', random_state=0,
                                         reg_alpha=0, reg_lambda=1)

    # Note: Direct comparison of complex object initialization might fail if internal defaults change,
    # but we test against the documented expectation structure.
    assert classifier.get_params() == expected_classifier.get_params()
    # Also verify that it was fitted (e.g., checking if n_estimators is set, though fit might change internal state)
    assert classifier.n_estimators == 100