from unittest.mock import Mock
import pytest
import numpy as np
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeRegressor
from source_module import GradientBoostingClassifier

@pytest.fixture
def sample_data():
    """Fixture to load Iris dataset features and target."""
    iris = load_iris()
    X = iris.data
    y = iris.target
    return X, y

@pytest.fixture
def initialized_clf():
    """Fixture to initialize GradientBoostingClassifier."""
    return GradientBoostingClassifier(n_estimators=5, learning_rate=0.1)

def test_init_parameters_default():
    """Test initialization with default parameters."""
    clf = GradientBoostingClassifier()
    assert clf.n_estimators == 100
    assert clf.learning_rate == 0.1
    assert len(clf.models) == 0

def test_init_custom_parameters():
    """Test initialization with custom parameters."""
    clf = GradientBoostingClassifier(n_estimators=10, learning_rate=0.5)
    assert clf.n_estimators == 10
    assert clf.learning_rate == 0.5
    assert len(clf.models) == 0

def test_fit_updates_models_count(initialized_clf, sample_data):
    """Test that fit method correctly populates the models list."""
    X, y = sample_data
    n_estimators = initialized_clf.n_estimators
    
    initialized_clf.fit(X, y)
    
    # Check if the number of models matches n_estimators
    assert len(initialized_clf.models) == n_estimators

def test_fit_model_type_and_structure(initialized_clf, sample_data):
    """Test that models stored in self.models are DecisionTreeRegressor objects."""
    X, y = sample_data
    
    initialized_clf.fit(X, y)
    
    for model, lr in initialized_clf.models:
        assert isinstance(model, DecisionTreeRegressor)
        assert isinstance(lr, float)

def test_gradient_shape_correctness():
    """Test that the gradient method returns an array of the same shape as target."""
    clf = GradientBoostingClassifier(n_estimators=1, learning_rate=0.1)
    target = np.array([0, 1, 0, 1])
    # Mock y_pred to ensure deterministic residual calculation
    y_pred = np.array([0.2, 0.8, 0.3, 0.7])
    
    residuals = clf.gradient(target, y_pred)
    
    assert residuals.shape == target.shape

def test_gradient_calculation_values():
    """Test the numerical calculation of the gradient for known inputs."""
    clf = GradientBoostingClassifier(n_estimators=1, learning_rate=0.1)
    target = np.array([0, 1, 0, 1])
    y_pred = np.array([0.2, 0.8, 0.3, 0.7])
    
    # Expected calculation: -target / (1 + exp(target * y_pred))
    # Index 0: -0 / (1 + exp(0 * 0.2)) = 0 / (1 + 1) = 0.0
    # Index 1: -1 / (1 + exp(1 * 0.8)) = -1 / (1 + 2.2255...) approx -0.3100
    # Index 2: -0 / (1 + exp(0 * 0.3)) = 0 / (1 + 1) = 0.0
    # Index 3: -1 / (1 + exp(1 * 0.7)) = -1 / (1 + 2.0137...) approx -0.3320
    
    expected_residuals = np.array([0.0, -1 / (1 + np.exp(0.8)), 0.0, -1 / (1 + np.exp(0.7))])
    
    residuals = clf.gradient(target, y_pred)
    
    np.testing.assert_allclose(residuals, expected_residuals, atol=1e-6)


def test_predict_output_shape(initialized_clf, sample_data):
    """Test that predict method returns an array with the same shape as features."""