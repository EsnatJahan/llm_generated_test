from unittest.mock import Mock
import pytest
import numpy as np
from source_module import sigmoid, DenseLayer, BPNN

@pytest.fixture
def sample_input():
    """Fixture for sample input data."""
    return np.array([[1.0, 2.0], [3.0, 4.0]])

@pytest.fixture
def sample_output():
    """Fixture for sample output data."""
    return np.array([[0.9, 0.1], [0.2, 0.8]])

@pytest.fixture
def dense_layer_initialized():
    """Fixture for a DenseLayer initialized with specific parameters."""
    layer = DenseLayer(units=3, learning_rate=0.1)
    layer.initializer(back_units=2)
    return layer

def test_sigmoid(sample_input):
    """Test the sigmoid function with known inputs."""
    x = np.array([-100, 0, 100])
    expected = np.array([
        1 / (1 + np.exp(100)),
        1 / (1 + np.exp(0)),
        1 / (1 + np.exp(-100))
    ])
    result = sigmoid(x)
    np.testing.assert_allclose(result, expected)

def test_dense_layer_initialization(dense_layer_initialized):
    """Test DenseLayer initialization parameters."""
    layer = dense_layer_initialized
    assert layer.units == 3
    assert layer.learn_rate == 0.1
    assert layer.is_input_layer is False
    assert layer.weight is not None
    assert layer.bias is not None
    assert layer.activation is sigmoid

def test_dense_layer_initializer_no_activation():
    """Test initializer when activation is None (should default to sigmoid)."""
    layer = DenseLayer(units=2, activation=None)
    layer.initializer(back_units=1)
    assert layer.activation is sigmoid

def test_dense_layer_forward_propagation_input_layer(sample_input):
    """Test forward propagation when the layer is the input layer."""
    layer = DenseLayer(units=2, is_input_layer=True)
    xdata = sample_input
    output = layer.forward_propagation(xdata)
    
    # For input layer, output should be xdata
    np.testing.assert_array_equal(output, xdata)
    assert layer.xdata is xdata

def test_dense_layer_forward_propagation_hidden_layer(dense_layer_initialized, sample_input):
    """Test forward propagation for a standard hidden layer."""
    layer = dense_layer_initialized
    xdata = np.array([[1.0, 2.0]]) # Batch size 1, 2 features
    
    # Manually set weight and bias for deterministic testing if initializer is random
    # Since initializer uses random, we test the structure and output type primarily.
    
    output = layer.forward_propagation(xdata)
    
    # Output shape should be (units,) -> (3,)
    assert output.shape == (3,)
    assert isinstance(output, np.ndarray)
    assert layer.output is not None

def test_dense_layer_back_propagation(dense_layer_initialized, sample_input):
    """Test the back propagation step and weight/bias update."""
    layer = dense_layer_initialized
    
    # Setup for forward pass to populate necessary attributes (xdata, output)
    xdata = np.array([[1.0, 2.0]])
    layer.forward_propagation(xdata)
    
    # Mock gradient input (must match output shape, which is (3,))
    mock_gradient = np.array([0.5, -0.2, 0.1])
    
    # Store initial weights/biases for comparison (though they are updated in place)
    initial_weight = layer.weight.copy()
    initial_bias = layer.bias.copy()
    
    gradient = layer.back_propagation(mock_gradient)
    
    # Check if gradient is returned (should be a matrix/ndarray)
    assert gradient is not None
    assert gradient.shape == (1, 2) # Based on internal logic: np.dot(gradient, self._gradient_x).T where _gradient_x is (3, 2) -> (1, 2)

    # Check if weights and biases have been updated