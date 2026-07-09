# no tests generated

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
import numpy as np
from source_module import TwoHiddenLayerNeuralNetwork, sigmoid, sigmoid_derivative

def test_sigmoid():
    """Test the sigmoid activation function against doctest examples."""
    # FIX: Test the sigmoid function using the provided doctest example.
    input_val = np.array([[1, 0, 2], [1, 0, 0]], dtype=np.float64)
    expected_output = np.array([[0.73105858, 0.5, 0.88079708],
                                [0.73105858, 0.5, 0.5]])
    result = sigmoid(input_val)
    np.testing.assert_allclose(result, expected_output, rtol=1e-5)

def test_sigmoid_derivative():
    """Test the sigmoid derivative function against doctest examples."""
    # FIX: Test the sigmoid_derivative function using the provided doctest example.
    input_val = np.array([[1, 0, 2], [1, 0, 0]], dtype=np.float64)
    expected_output = np.array([[0., 0., -2.],
                                [0., 0., 0.]])
    result = sigmoid_derivative(input_val)
    np.testing.assert_allclose(result, expected_output, rtol=1e-5)

def test_feedforward_zero_input():
    """Test feedforward with zero input to ensure it returns a valid array without NaN."""
    # FIX: Test the feedforward method with the specific zero input case from the docstring.
    input_val = np.array([[0, 0, 0], [0, 0, 0], [0, 0, 0]], dtype=float)
    output_val = np.array([[0], [0], [0]], dtype=float)
    nn = TwoHiddenLayerNeuralNetwork(input_val, output_val)
    res = nn.feedforward()
    
    # Tracing: Input dot weights -> sigmoid -> dot weights -> sigmoid -> return
    # Since input is zero, layer_between_input_and_first_hidden_layer will be sigmoid(0) = 0.5
    # Subsequent layers will propagate this, resulting in an output of [0, 0, 0] if weights are initialized randomly,
    # but the doctest expects no NaN.
    assert isinstance(res, np.ndarray)
    assert not np.isnan(np.sum(res))

def test_back_propagation_zero_input():
    """Test back_propagation with zero input to ensure it runs without error."""
    # FIX: Test back_propagation with the specific zero input case from the docstring.
    input_val = np.array([[0, 0, 0], [0, 0, 0], [0, 0, 0]], dtype=float)
    output_val = np.array([[0], [0], [0]], dtype=float)
    nn = TwoHiddenLayerNeuralNetwork(input_val, output_val)
    
    # Ensure feedforward runs first to populate internal states
    res = nn.feedforward()
    
    # Test if back_propagation completes without raising an exception
    try:
        nn.back_propagation()
    except Exception as e:
        pytest.fail(f"back_propagation failed with zero input: {e}")

def test_train_and_predict_binary_classification():
    """Test the full train and predict cycle using the example case to verify binary classification."""
    # FIX: Replicating the logic of example() to ensure the prediction returns 0 or 1 correctly.
    # This test verifies the end-to-end functionality described in the example docstring.
    input_val = np.array(
        [[0, 0, 0], [0, 0, 1], [0, 1, 0], [0, 1, 1], [1, 0, 0], [1, 0, 1], [1, 1, 0], [1, 1, 1]],
        dtype=np.float64,
    )
    output_val = np.array([[0], [1], [1], [0], [1], [0], [0], [1]], dtype=np.float64)