from cv2 import destroyAllWindows, imread, imshow, waitKey
import pytest
import numpy as np
from unittest.mock import MagicMock
from source_module import NearestNeighbour

@pytest.fixture
def mock_image():
    """Fixture to create a mock image array."""
    # Create a simple 2x2 image (Height=2, Width=2, Channels=3)
    img = np.array([
        [[10, 20, 30], [40, 50, 60]],  # Row 0
        [[70, 80, 90], [100, 110, 120]] # Row 1
    ], dtype=np.uint8)
    return img

@pytest.fixture
def setup_nn(mock_image):
    """Fixture to set up a NearestNeighbour instance."""
    # Initialize with src_w=2, src_h=2
    dst_width = 4
    dst_height = 3
    nn = NearestNeighbour(mock_image, dst_width, dst_height)
    # Initial ratios: ratio_x = 2/4 = 0.5, ratio_y = 2/3 approx 0.666...
    return nn

def test_initialization_success(mock_image):
    """Test successful initialization of NearestNeighbour."""
    dst_width = 10
    dst_height = 5
    nn = NearestNeighbour(mock_image, dst_width, dst_height)

    assert nn.img is mock_image
    assert nn.src_w == 2
    assert nn.src_h == 2
    assert nn.dst_w == 10
    assert nn.dst_h == 5
    # Check initial ratio calculation
    assert nn.ratio_x == 2 / 10  # 0.2
    assert nn.ratio_y == 2 / 5   # 0.4

def test_initialization_negative_dimensions_raises_value_error():
    """Test that initialization raises ValueError for negative dimensions."""
    mock_image = np.zeros((10, 10, 3), dtype=np.uint8)
    with pytest.raises(ValueError, match="Destination width/height should be > 0"):
        NearestNeighbour(mock_image, -1, 10)
    
    with pytest.raises(ValueError, match="Destination width/height should be > 0"):
        NearestNeighbour(mock_image, 10, -1)

def test_get_x_correctness_based_on_doctest_logic(setup_nn):
    """
    Test get_x based on the logic derived from the doctest example.
    
    Note: The doctest implies that if ratio_x is 0.5 and x=4, result is 2.
    We must manually set the ratio to match the doctest's setup for verification.
    """
    nn = setup_nn
    # Set ratio_x to 0.5 as per doctest setup
    nn.ratio_x = 0.5
    
    # Test case from doctest: get_x(4) should return 2
    assert nn.get_x(4) == 2

    # Test another case: get_x(8) should return 4
    assert nn.get_x(8) == 4
    
    # Test boundary case: get_x(0) should return 0
    assert nn.get_x(0) == 0

def test_get_x_with_different_ratio():
    """Test get_x calculation with a different ratio."""
    nn = NearestNeighbour(np.zeros((10, 10, 3), dtype=np.uint8), 10, 10)
    nn.ratio_x = 0.25  # src_w=10, dst_w=10 -> ratio_x = 1.0. Let's set it to 0.25 for testing.
    
    # If ratio_x = 0.25, get_x(8) should be int(0.25 * 8) = int(2.0) = 2
    assert nn.get_x(8) == 2
    
    # If ratio_x = 0.25, get_x(10) should be int(0.25 * 10) = int(2.