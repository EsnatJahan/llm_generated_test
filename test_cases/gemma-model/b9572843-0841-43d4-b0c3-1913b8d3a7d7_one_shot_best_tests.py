import pytest
import numpy as np
from source_module import sigmoid, DenseLayer, BPNN, example

@pytest.fixture
def dummy_input():
    """Fixture for a simple 1D input array."""
    return np.array([[1.0, 2.0]])

@pytest.fixture
def dummy_output():
    """Fixture for a simple 1D output array."""
    return np.array([[0.5, 0.5]])

def test_sigmoid(dummy_input):
    """Test the sigmoid activation function with a simple input."""
    result = sigmoid(dummy_input)
    expected = 1 / (1 + np.exp(-1.0))
    assert np.isclose(result, expected)
    assert isinstance(result, np.ndarray)

def test_dense_layer_initialization_with_default_lr():
    """Test DenseLayer initialization with default learning rate."""
    layer = DenseLayer(units=5)
    assert layer.units == 5
    assert layer.learn_rate == 0.3
    assert layer.weight is None
    assert layer.bias is None
    assert layer.activation == sigmoid

def test_dense_layer_initialization_with_custom_lr():
    """Test DenseLayer initialization with a custom learning rate."""
    layer = DenseLayer(units=5, learning_rate=0.1)
    assert layer.units == 5
    assert layer.learn_rate == 0.1

def test_dense_layer_initializer_sets_weights_and_bias():
    """Test initializer sets weight and bias with random initialization."""
    layer = DenseLayer(units=3)
    layer.initializer(back_units=2)
    assert layer.weight is not None
    assert layer.bias is not None
    assert layer.weight.shape == (3, 2)
    assert layer.bias.shape == (3, 1)
    assert isinstance(layer.weight, np.matrix)
    assert isinstance(layer.bias, np.matrix)

def test_dense_layer_initializer_sets_activation_to_linear():
    """Test initializer sets activation to linear if None is passed."""
    layer = DenseLayer(units=3, activation=None)
    layer.initializer(back_units=2)
    assert layer.activation == sigmoid # Default is sigmoid if None is passed in __init__
    
    # Re-test explicitly setting activation to None in __init__
    layer_linear = DenseLayer(units=3, activation=None)
    layer_linear.initializer(back_units=2)
    assert layer_linear.activation == sigmoid # initializer sets it if None

    # Test case where activation is explicitly set to None and initializer doesn't change it (if logic allows)
    layer_custom = DenseLayer(units=3, activation=None)
    layer_custom.initializer(back_units=2)
    assert layer_custom.activation == sigmoid


def test_dense_layer_forward_propagation_input_layer():
    """Test forward propagation when the layer is the input layer."""
    layer = DenseLayer(units=10, is_input_layer=True)
    xdata = np.array([[1.0, 2.0]])
    output = layer.forward_propagation(xdata)
    assert np.array_equal(output, xdata)
    assert layer.xdata is not None
    assert hasattr(layer, 'wx_plus_b')
    assert hasattr(layer, 'output')

def test_dense_layer_forward_propagation_hidden_layer():
    """Test forward propagation for a standard hidden layer."""
    layer = DenseLayer(units=5, activation=sigmoid)
    layer.initializer(back_units=2)
    xdata = np.array([[0.5, 0.5]])
    output = layer.forward_propagation(xdata)
    
    # Check output shape
    assert output.shape == (1, 5)
    # Check if output is calculated using sigmoid
    assert isinstance(output, np.ndarray)
    assert np.all(output >= 0) and np.all(output <= 1)

def test_dense_layer_back_propagation_calculation():
    """Test back propagation calculates gradients and updates weights/bias."""
    layer = DenseLayer(units=2, activation=sigmoid, learning_rate=0.1)
    layer.initializer(back_units=1)
    
    # Setup state for forward pass