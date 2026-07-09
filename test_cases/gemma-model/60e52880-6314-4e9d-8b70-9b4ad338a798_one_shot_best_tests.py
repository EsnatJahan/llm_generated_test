import pytest
import numpy as np
from source_module import sigmoid, sigmoid_derivative, TwoHiddenLayerNeuralNetwork

@pytest.fixture
def zero_input():
    """Fixture for zero input arrays matching the doctest scenario."""
    return np.array(([0, 0, 0], [0, 0, 0], [0, 0, 0]), dtype=np.float64)

@pytest.fixture
def zero_output():
    """Fixture for zero output arrays matching the doctest scenario."""
    return np.array(([0], [0], [0]), dtype=np.float64)

@pytest.fixture
def specific_input_output():
    """Fixture for the specific input/output used in the example/doctests."""
    input_val = np.array(([0, 0, 0], [0, 1, 0], [0, 0, 1]), dtype=np.float64)
    output_val = np.array(([0], [1], [1]), dtype=np.float64)
    return input_val, output_val

def test_sigmoid_output_values():
    """Tests the sigmoid function with specific inputs based on doctest."""
    input_val = np.array(([1, 0, 2], [1, 0, 0]), dtype=np.float64)
    expected = np.array([[0.73105858, 0.5, 0.88079708],
                         [0.73105858, 0.5, 0.5]])
    result = sigmoid(input_val)
    np.testing.assert_array_almost_equal(result, expected)

def test_sigmoid_derivative_output_values():
    """Tests the sigmoid_derivative function with specific inputs based on doctest."""
    input_val = np.array(([1, 0, 2], [1, 0, 0]), dtype=np.float64)
    expected = np.array([[0., 0., -2.],
                         [0., 0., 0.]])
    result = sigmoid_derivative(input_val)
    np.testing.assert_array_almost_equal(result, expected)

def test_sigmoid_derivative_at_zero_input():
    """Tests sigmoid_derivative when input values are zero."""
    input_val = np.array([[0.0], [0.0]])
    # Derivative of sigmoid(0) is 0.5 * (1 - 0.5) = 0.25 if input is scalar,
    # but here we check the actual implementation: value * (1 - value)
    # If value is 0, derivative is 0.
    expected = np.array([[0.0], [0.0]])
    result = sigmoid_derivative(input_val)
    np.testing.assert_array_almost_equal(result, expected)

def test_two_hidden_layer_neural_network_initialization(zero_input, zero_output):
    """Tests the __init__ method to ensure weights and predicted_output are initialized correctly."""
    nn = TwoHiddenLayerNeuralNetwork(zero_input, zero_output)

    # Check if predicted_output is initialized to zeros matching output shape
    assert np.array_equal(nn.predicted_output, np.zeros(zero_output.shape))

    # Check weight shapes based on input shape (3 features)
    # input_layer_and_first_hidden_layer_weights shape: (input_nodes, 4) -> (3, 4)
    assert nn.input_layer_and_first_hidden_layer_weights.shape == (zero_input.shape[1], 4)
    # first_hidden_layer_and_second_hidden_layer_weights shape: (4, 3)
    assert nn.first_hidden_layer_and_second_hidden_layer_weights.shape == (4, 3)
    # second_hidden_layer_and_output_layer_weights shape: (3, 1)
    assert nn.second_hidden_layer_and_output_layer_weights.shape == (3, 1)


def test_feedforward_zero_input_zero_output(zero_input, zero_output):
    """Tests feedforward with zero input and zero output, checking for NaN."""