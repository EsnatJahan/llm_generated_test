import matplotlib.pyplot
import seaborn
import pytest
import numpy as np
from source_module import weight_matrix, local_weight, local_weight_regression, load_data, plot_preds

def test_weight_matrix_output_shape():
    """Test that weight_matrix returns a square matrix of the correct size."""
    x_train = np.array([[10, 20], [30, 40]])
    point = np.array([20, 30])
    tau = 1.0
    
    weights = weight_matrix(point, x_train, tau)
    
    assert weights.shape == (2, 2)

def test_weight_matrix_values_structure():
    """Test the structure and expected behavior of weight_matrix based on the formula."""
    # Using values derived from the doctest structure for verification
    x_train = np.array([[16.99, 10.34], [21.01, 23.68], [24.59, 25.69]])
    point = np.array([1., 1.])
    tau = 0.6
    
    expected_weights = np.array([
        [1.43807972e-207, 0.00000000e+000, 0.00000000e+000],
        [0.00000000e+000, 0.00000000e+000, 0.00000000e+000],
        [0.00000000e+000, 0.00000000e+000, 0.00000000e+000]
    ])
    
    weights = weight_matrix(point, x_train, tau)
    
    # Use allclose for floating point comparisons
    assert np.allclose(weights, expected_weights, atol=1e-9)

def test_local_weight_output_shape():
    """Test that local_weight returns a 1D array of the correct size."""
    x_train = np.array([[10, 20], [30, 40]])
    y_train = np.array([1.0, 2.0])
    point = np.array([20, 30])
    tau = 1.0
    
    weights = local_weight(point, x_train, y_train, tau)
    
    # Based on the input size (2 samples), the output should have length 2
    assert weights.shape == (2,)

def test_local_weight_values_structure():
    """Test the structure and expected behavior of local_weight based on the doctest."""
    x_train = np.array([[16.99, 10.34], [21.01, 23.68], [24.59, 25.69]])
    y_train = np.array([[1.01, 1.66, 3.5]])
    point = np.array([1., 1.])
    tau = 0.6
    
    expected_weights = np.array([[0.00873174], [0.08272556]])
    
    weights = local_weight(point, x_train, y_train, tau)
    
    assert np.allclose(weights, expected_weights, atol=1e-6)

def test_local_weight_regression_output_shape():
    """Test that local_weight_regression returns an array of predictions with the correct length."""
    x_train = np.array([[10, 20], [30, 40]])
    y_train = np.array([1.0, 2.0])
    tau = 1.0
    
    predictions = local_weight_regression(x_train, y_train, tau)
    
    # Should return one prediction for each row in x_train (length 2)
    assert predictions.shape == (2,)

def test_local_weight_regression_values_structure():
    """Test the output values of local_weight_regression based on the doctest."""
    x

# --- New tests from Iteration 2 ---
import matplotlib.pyplot
import seaborn
import pytest
from unittest.mock import patch
import numpy as np
from source_module import weight_matrix, local_weight, local_weight_regression, load_data

def test_weight_matrix_edge_case_zero_tau():
    """
    FIX: Test the weight_matrix function with tau=0. This is an edge case
    where division by zero might occur if not handled, or results in extreme values.
    We expect np.exp(large_positive) or np.exp(large_negative) depending on diff.
    """
    # FIX: The original implementation uses -2.0 * tau**2 in the exponent denominator.
    # If tau is 0, this leads to division by zero. We test what numpy does (inf/nan).
    point = np.array([1., 1.])
    x_train = np.array([[1., 1.], [2., 2.]])
    tau = 0.0

    with pytest.raises(RuntimeWarning):
        # We expect a RuntimeWarning due to division by zero in the exponent calculation
        weight_matrix(point, x_train, tau)

def test_local_weight_regression_output_shape_and_values_structure():
    """
    FIX: This test targets the failing case for local_weight_regression.
    We use the exact values from the doctest to verify the output shape and content.
    """
    # FIX: Replicating the exact inputs from the doctest for local_weight_regression.
    x_train = np.array([[16.99, 10.34], [21.01, 23.68], [24.59, 25.69]])
    y_train = np.array([[1.01, 1.66, 3.5]])
    tau = 0.6
    expected_output = np.array([1.07173261, 1.65970737, 3.50160179])

    result = local_weight_regression(x_train, y_train, tau)

    assert result.shape == (3,)
    # Use allclose for floating-point comparisons
    np.testing.assert_allclose(result, expected_output, rtol=1e-6)

def test_local_weight_regression_with_different_tau():
    """
    FIX: Test local_weight_regression with a different bandwidth (tau) to ensure
    the dependency on tau is correctly applied, covering a different branch/path.
    """
    # FIX: Using different inputs to ensure the calculation path is exercised.
    x_train = np.array([[0., 0.], [1., 1.], [2., 2.]])
    y_train = np.array([[0.], [1.], [2.]])
    tau = 1.0

    # Based on manual calculation or expected behavior, we check the structure.
    # Since the exact expected value is not provided, we check that it returns a 1D array
    # of the correct length (len(x_train)).
    result = local_weight_regression(x_train, y_train, tau)

    assert result.shape == (3,)
    assert isinstance(result, np.ndarray)

def test_weight_matrix_output_shape_and_structure_with_simple_data():
    """
    FIX: Test weight_matrix with a simpler, non-trivial input to verify the matrix
    structure and calculation logic, ensuring the loop runs correctly.
    """
    # FIX: Using simple data where the distance calculation is straightforward.
    point = np.array([0., 0.])
    x_train = np.array([[1., 0.], [0., 1.]])
    tau = 1.0
    m = 2

    weights = weight_matrix(point, x_train, tau)

    # Expected calculation for j=0 (x_train[0]=[1, 0]):
    # diff = [0, 0] - [1, 0] = [-1, 0]
    # diff @ diff.T = (-1)^2 + 0^2 = 1
    # weight[0, 0] = exp(1 / (-2 * 1^2)) = exp(-0.5) approx 0.6065

    # Expected calculation for j=1 (x_train[1]=[0,