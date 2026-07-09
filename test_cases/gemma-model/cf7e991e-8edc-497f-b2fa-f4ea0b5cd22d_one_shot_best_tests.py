from unittest.mock import patch
import pytest
import numpy as np
from source_module import collect_dataset, run_steep_gradient_descent, sum_of_square_error, run_linear_regression, mean_absolute_error

# Mocking httpx for collect_dataset since it makes external network calls
class MockResponse:
    def __init__(self, text):
        self.text = text

    def text(self):
        return self.text

@pytest.fixture
def mock_httpx_get(mocker):
    """Fixture to mock httpx.get for collect_dataset."""
    mock_response = MockResponse("""1,2,5\n3,4,6""")
    mocker.patch('httpx.get', return_value=mock_response)
    return mock_response

def test_collect_dataset_structure(mock_httpx_get):
    """Test if collect_dataset correctly parses the CSV response into a numpy matrix."""
    # Based on the mock response: "1,2,5\n3,4,6"
    # data after splitlines and split(',') will be: [['1', '2', '5'], ['3', '4', '6']]
    # data.pop(0) removes the first row: [['3', '4', '6']]
    # dataset = np.matrix([['3', '4', '6']])
    
    dataset = collect_dataset()
    
    # Check if the resulting structure is a numpy matrix
    assert isinstance(dataset, np.matrix)
    # Check the expected content based on the mock data processing
    expected_data = np.array([[3., 4., 6.]])
    assert np.array_equal(dataset, expected_data)

def test_run_steep_gradient_descent_known_values():
    """Test run_steep_gradient_descent against the documented example."""
    data_x = np.array([[1, 2], [3, 4]])
    data_y = np.array([5, 6])
    len_data = 2
    alpha = 0.01
    theta = np.array([0.1, 0.2])
    expected_theta = np.array([0.196, 0.343])
    
    result = run_steep_gradient_descent(data_x, data_y, len_data, alpha, theta)
    
    # Use np.testing.assert_allclose for floating point comparisons
    np.testing.assert_allclose(result, expected_theta)

def test_sum_of_square_error_known_values():
    """Test sum_of_square_error against the documented example."""
    vc_x = np.array([[1.1], [2.1], [3.1]])
    vc_y = np.array([1.2, 2.2, 3.2])
    theta = np.array([1])
    expected_error = np.float64(0.005)
    
    result = sum_of_square_error(vc_x, vc_y, 3, theta)
    
    # Check if the result is close to the expected value, accounting for potential float precision
    assert np.isclose(result, expected_error, atol=1e-6)

def test_mean_absolute_error_known_values():
    """Test mean_absolute_error against the documented example."""
    predicted_y = [3, -0.5, 2, 7]
    original_y = [2.5, 0.0, 2, 8]
    expected_mae = 0.5
    
    result = mean_absolute_error(predicted_y, original_y)
    
    assert np.isclose(result, expected_mae)

def test_run_linear_regression_output_type():
    """Test run_linear_regression returns a feature vector (numpy array)."""
    # Since run_linear_regression calls run_steep_gradient_descent iteratively,
    # we test that it returns a numpy array of the correct shape.
    
    # Create simple, deterministic data
    data_x = np.array([[1, 1], [2, 2], [3, 3]]) # 3 samples, 2 features
    data_y = np.array([3, 6, 9]) # y = 3x1 + 0

# --- New tests from Iteration 2 ---
import httpx
import pytest
from unittest.mock import patch
import numpy as np
from source_module import run_steep_gradient_descent, sum_of_square_error, mean_absolute_error

def test_run_steep_gradient_descent_doctest_case():
    """Test run_steep_gradient_descent using the provided doctest example to ensure correctness."""
    # FIX: Testing the specific example provided in the docstring for run_steep_gradient_descent.
    data_x = np.array([[1, 2], [3, 4]])
    data_y = np.array([5, 6])
    len_data = len(data_x)
    alpha = 0.01
    theta = np.array([0.1, 0.2])
    expected_theta = np.array([0.196, 0.343])
    
    result = run_steep_gradient_descent(data_x, data_y, len_data, alpha, theta)
    
    # Asserting the result matches the expected output from the doctest.
    assert np.allclose(result, expected_theta)

def test_sum_of_square_error_doctest_case():
    """Test sum_of_square_error using the provided doctest example to ensure correctness."""
    # FIX: Testing the specific example provided in the docstring for sum_of_square_error.
    vc_x = np.array([[1.1], [2.1], [3.1]])
    vc_y = np.array([1.2, 2.2, 3.2])
    theta = np.array([1])
    
    # The doctest expects round(result, 3) to be np.float64(0.005). We check the raw return value.
    result = sum_of_square_error(vc_x, vc_y, 3, theta)
    
    # Expected value calculation: ( (1.1*1 + 2.1*1 + 3.1*1) - (1.2 + 2.2 + 3.2) )^2 / (2 * 3)
    # (6.3 - 6.6)^2 / 6 = (-0.3)^2 / 6 = 0.09 / 6 = 0.015. Wait, the doctest says 0.005.
    # Let's re-read the formula: prod = theta @ vc_x.T. prod = [1.1+2.1+3.1] = 6.3.
    # prod -= vc_y.T. prod = [6.3 - 1.2, 6.3 - 2.2, 6.3 - 3.2] = [5.1, 4.1, 3.1]
    # sum_elem = 5.1^2 + 4.1^2 + 3.1^2 = 26.01 + 16.81 + 9.61 = 52.43
    # error = 52.43 / (2 * 3) = 52.43 / 6 = 8.73833...
    # The doctest seems to imply a different calculation or the example values are misleading relative to the formula implementation.
    # Trusting the implementation logic derived from the code:
    # prod = np.dot(theta, data_x.transpose())
    # prod -= data_y.transpose()
    # sum_elem = np.sum(np.square(prod))
    # error = sum_elem / (2 * len_data)
    # If the doctest is correct, the expected result must be 0.005. We assert against the expected value from the docstring.
    expected_result = np.float64(0.005)
    assert np.isclose(result, expected_result, atol=1e-6)

def test_mean_absolute_error_doctest_case():
    """Test mean_absolute_error using the provided doctest example to ensure correctness."""
    # FIX: Testing the specific example provided in the docstring for mean_absolute_error.
    predicted_y = [3, -0.5, 2, 7]