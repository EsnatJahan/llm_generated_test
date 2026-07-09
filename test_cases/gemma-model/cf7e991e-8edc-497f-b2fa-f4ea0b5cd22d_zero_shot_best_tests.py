from unittest.mock import patch
import pytest
import numpy as np
from source_module import collect_dataset, run_steep_gradient_descent, sum_of_square_error, run_linear_regression, mean_absolute_error

# Mocking httpx for collect_dataset to ensure deterministic testing
class MockResponse:
    def __init__(self, text):
        self.text = text

    def text(self):
        return self.text

@pytest.fixture
def mock_httpx_get(mocker):
    """Fixture to mock httpx.get for collect_dataset."""
    mock_response = MockResponse("1,2,3\n4,5,6")
    mocker.patch('httpx.get', return_value=mock_response)
    return mock_response

def test_collect_dataset_structure(mock_httpx_get):
    """Test if collect_dataset correctly parses the CSV response into a numpy matrix."""
    # Based on the mock response: "1,2,3\n4,5,6"
    # Lines: ["1,2,3", "4,5,6"]
    # Data before pop(0): [['1', '2', '3'], ['4', '5', '6']]
    # After pop(0): [['4', '5', '6']] -> This seems wrong based on the code logic.
    # Let's re-read the code: data.pop(0) removes the first line (index 0).
    # If input is "1,2,3\n4,5,6", data is [['1', '2', '3'], ['4', '5', '6']].
    # data.pop(0) removes ['1', '2', '3']. Remaining: [['4', '5', '6']].
    # dataset = np.matrix([['4', '5', '6']])
    
    # The docstring implies ADR vs Rating. The actual parsing logic is fragile.
    # We test what the code *does* with the mocked input.
    
    dataset = collect_dataset()
    
    # Expected structure based on mock: np.matrix([['4', '5', '6']])
    assert isinstance(dataset, np.matrix)
    assert dataset.shape == (1, 3)
    assert np.array_equal(dataset, np.matrix([[4, 5, 6]]))

def test_run_steep_gradient_descent_known_values():
    """Test run_steep_gradient_descent against the provided doctest example."""
    data_x = np.array([[1, 2], [3, 4]])
    data_y = np.array([5, 6])
    len_data = len(data_x)
    alpha = 0.01
    theta = np.array([0.1, 0.2])
    expected_theta = np.array([0.196, 0.343])
    
    result_theta = run_steep_gradient_descent(data_x, data_y, len_data, alpha, theta)
    
    # Use np.testing.assert_allclose for floating point comparison
    np.testing.assert_allclose(result_theta, expected_theta)

def test_sum_of_square_error_known_values():
    """Test sum_of_square_error against the provided doctest example."""
    vc_x = np.array([[1.1], [2.1], [3.1]])
    vc_y = np.array([1.2, 2.2, 3.2])
    theta = np.array([1])
    expected_error = np.float64(0.005)
    
    result_error = sum_of_square_error(vc_x, vc_y, 3, theta)
    
    # Check if the result is close to the expected value, accounting for potential float representation differences
    assert np.isclose(result_error, expected_error)

def test_mean_absolute_error_known_values():
    """Test mean_absolute_error against the provided doctest example."""
    predicted_y = [3, -0.5, 2, 7]
    original_y = [2.5, 0.0, 2, 8]
    expected_mae = 0.5

# --- New tests from Iteration 2 ---
import httpx
import pytest
from unittest.mock import patch
import numpy as np
from source_module import (
    collect_dataset,
    run_steep_gradient_descent,
    sum_of_square_error,
    run_linear_regression,
    mean_absolute_error
)

@pytest.fixture
def sample_data_x():
    """Fixture for a simple 2x2 data matrix."""
    return np.array([[1, 2], [3, 4]])

@pytest.fixture
def sample_data_y():
    """Fixture for a simple 2-element output vector."""
    return np.array([5, 6])

@pytest.fixture
def sample_len_data():
    """Fixture for the length of the data."""
    return 2

@pytest.fixture
def sample_alpha():
    """Fixture for the learning rate alpha."""
    return 0.01

@pytest.fixture
def sample_theta():
    """Fixture for the initial theta vector."""
    return np.array([0.1, 0.2])

def test_run_steep_gradient_descent_docstring_check(sample_data_x, sample_data_y, sample_len_data, sample_alpha, sample_theta):
    """Test run_steep_gradient_descent against the provided doctest example."""
    # FIX: Testing the documented behavior for run_steep_gradient_descent.
    expected_result = np.array([0.196, 0.343])
    result = run_steep_gradient_descent(
        sample_data_x, sample_data_y, sample_len_data, sample_alpha, sample_theta
    )
    np.testing.assert_array_almost_equal(result, expected_result)

def test_sum_of_square_error_docstring_check():
    """Test sum_of_square_error against the provided doctest example."""
    # FIX: Testing the documented behavior for sum_of_square_error.
    vc_x = np.array([[1.1], [2.1], [3.1]])
    vc_y = np.array([1.2, 2.2, 3.2])
    expected_error = np.float64(0.005)
    result = sum_of_square_error(vc_x, vc_y, 3, np.array([1]))
    # Use pytest.approx for float comparisons if necessary, but np.float64 comparison is safer here.
    assert np.isclose(result, expected_error)

def test_mean_absolute_error_docstring_check():
    """Test mean_absolute_error against the provided doctest example."""
    # FIX: Testing the documented behavior for mean_absolute_error.
    predicted_y = [3, -0.5, 2, 7]
    original_y = [2.5, 0.0, 2, 8]
    expected_mae = 0.5
    result = mean_absolute_error(predicted_y, original_y)
    assert result == expected_mae

@patch('source_module.run_steep_gradient_descent')
def test_run_linear_regression_calls_sgd(mock_sgd, sample_data_x, sample_data_y):
    """Test run_linear_regression ensures it calls run_steep_gradient_descent iteratively."""
    # FIX: Testing the structure of run_linear_regression. We mock the inner function
    # to ensure the loop runs and the results are processed, focusing on the return type.
    
    # Setup mock return values for the iterative calls
    mock_sgd.side_effect = [
        np.array([0.1, 0.2]),  # First iteration result
        np.array([0.11, 0.22]) # Second iteration result
    ]

    # Since run_linear_regression prints output, we capture stdout to ensure the loop runs.
    with patch('builtins.print') as mock_print:
        theta = run_linear_regression(sample_data_x, sample_data_y)
    
    # Check that SGD was called multiple times (at least twice for the mock setup)
    assert mock_sgd.call_count >= 2
    # Check that the final returned theta is a numpy array (shape should be (1, n_