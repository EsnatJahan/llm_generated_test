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
def simple_clf():
    """Fixture for a GradientBoostingClassifier with minimal settings."""
    return GradientBoostingClassifier(n_estimators=2, learning_rate=0.5)

def test_init_initializes_attributes(simple_clf):
    """Test that the constructor initializes n_estimators, learning_rate, and models correctly."""
    assert simple_clf.n_estimators == 2
    assert simple_clf.learning_rate == 0.5
    assert isinstance(simple_clf.models, list)
    assert len(simple_clf.models) == 0

def test_fit_updates_models_count(sample_data, simple_clf):
    """Test that fitting the model correctly populates the models list based on n_estimators."""
    X, y = sample_data
    clf = GradientBoostingClassifier(n_estimators=3, learning_rate=0.1)
    clf.fit(X, y)
    assert len(clf.models) == 3

def test_fit_models_contain_decision_tree_regressors(sample_data, simple_clf):
    """Test that the models stored are DecisionTreeRegressor instances."""
    X, y = sample_data
    clf = GradientBoostingClassifier(n_estimators=1, learning_rate=0.1)
    clf.fit(X, y)
    
    # Check the type of the stored model
    model, lr = clf.models[0]
    assert isinstance(model, DecisionTreeRegressor)
    assert lr == 0.1

def test_gradient_calculates_correct_residuals(simple_clf):
    """Test the gradient method against known values for pseudo-residuals."""
    target = np.array([0, 1, 0, 1])
    y_pred = np.array([0.2, 0.8, 0.3, 0.7])
    
    # Expected calculation: -target / (1 + exp(target * y_pred))
    # Index 0: -0 / (1 + exp(0 * 0.2)) = 0 / (1 + 1) = 0.0
    # Index 1: -1 / (1 + exp(1 * 0.8)) = -1 / (1 + 2.2255) approx -0.3100
    # Index 2: -0 / (1 + exp(0 * 0.3)) = 0 / (1 + 1) = 0.0
    # Index 3: -1 / (1 + exp(1 * 0.7)) = -1 / (1 + 2.0137) approx -0.3320
    
    expected_residuals = np.array([
        0.0,
        -1 / (1 + np.exp(0.8)),
        0.0,
        -1 / (1 + np.exp(0.7))
    ])
    
    residuals = GradientBoostingClassifier().gradient(target, y_pred)
    
    assert residuals.shape == target.shape
    np.testing.assert_allclose(residuals, expected_residuals, atol=1e-5)

def test_predict_output_shape_after_fit(sample_data, simple_clf):
    """Test that the predict method returns an array with the same shape as the input features."""
    X, y = sample_data
    clf = GradientBoostingClassifier(n_estimators=1, learning_rate=0.1)
    clf.fit(X, y)
    
    # Test prediction on the training data
    y_pred = clf.predict(X)
    
    assert y_pred.shape == X.shape
    # Check that predictions are binary (-1 or 1)
    assert np.all(np.isin(y_pred, [-1, 1]))

def test_predict_output_shape_with_different_data(sample_data, simple_clf):
    """Test that the predict method handles different input shapes correctly."""

# --- New tests from Iteration 2 ---
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeRegressor
import pytest
from unittest.mock import patch
import numpy as np
from source_module import GradientBoostingClassifier

@pytest.fixture
def sample_features():
    """Fixture providing a simple 2D feature array."""
    return np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])

@pytest.fixture
def sample_target():
    """Fixture providing a simple 1D target array."""
    return np.array([0, 1, 0])

def test_init_initializes_attributes():
    """Test that the constructor correctly initializes n_estimators, learning_rate, and models list."""
    # FIX: Ensure initialization logic is tested explicitly, even if it passed before.
    clf = GradientBoostingClassifier(n_estimators=50, learning_rate=0.5)
    assert clf.n_estimators == 50
    assert clf.learning_rate == 0.5
    assert isinstance(clf.models, list)
    assert len(clf.models) == 0

def test_fit_updates_models_count():
    """Test that the fit method correctly populates the models list with the correct number of estimators."""
    # FIX: This test verifies the core logic described in the docstring: len(clf.models) == n_estimators.
    clf = GradientBoostingClassifier(n_estimators=5)
    X = np.array([[1], [2], [3], [4], [5]])
    y = np.array([0, 1, 0, 1, 0])
    clf.fit(X, y)
    assert len(clf.models) == 5

def test_fit_models_contain_decision_tree_regressors():
    """Test that every item appended to self.models is a tuple containing a DecisionTreeRegressor."""
    # FIX: Verify the structure of the stored models.
    clf = GradientBoostingClassifier(n_estimators=2)
    X = np.array([[1], [2], [3], [4]])
    y = np.array([0, 1, 0, 1])
    clf.fit(X, y)
    
    for model, lr in clf.models:
        assert isinstance(model, DecisionTreeRegressor)
        assert isinstance(lr, float)

def test_gradient_calculates_correct_residuals():
    """Test the gradient calculation using the values provided in the docstring example."""
    # FIX: Replicate the exact scenario from the docstring to ensure the mathematical formula is correct.
    clf = GradientBoostingClassifier(n_estimators=100, learning_rate=0.1)
    target = np.array([0, 1, 0, 1])
    y_pred = np.array([0.2, 0.8, 0.3, 0.7])
    
    residuals = clf.gradient(target, y_pred)
    
    # Check shape
    assert residuals.shape == target.shape
    
    # Check values based on formula: -target / (1 + exp(target * y_pred))
    expected_r1 = -0 / (1 + np.exp(0 * 0.2))  # 0 / (1 + 1) = 0
    expected_r2 = -1 / (1 + np.exp(1 * 0.8))  # -1 / (1 + 2.2255...) approx -0.3100
    expected_r3 = -0 / (1 + np.exp(0 * 0.3))  # 0 / (1 + 1) = 0
    expected_r4 = -1 / (1 + np.exp(1 * 0.7))  # -1 / (1 + 2.0137...) approx -0.3321
    
    assert np.isclose(residuals[0], expected_r1)
    assert np.isclose(residuals[1], expected_r2)
    assert np.isclose(residuals[2], expected_r3)
    assert np.isclose(residuals[3], expected_r4)

def test_predict_output_shape_after_fit():
    """Test that the predict method returns an array with the same shape as the input features."""
    # FIX: This test verifies the shape contract mentioned in the docstring.
    clf = GradientBoostingClassifier(n_estimators=3)