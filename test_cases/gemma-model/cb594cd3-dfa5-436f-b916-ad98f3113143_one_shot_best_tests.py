import pytest
import numpy as np
from source_module import convert_to_negative
from cv2 import imread

@pytest.fixture
def sample_image():
    """Fixture to create a small, simple 2x2 image (H, W, C) for testing."""
    # Create a 2x2 image with RGB values.
    # Pixel 1: [10, 20, 30]
    # Pixel 2: [255, 0, 127]
    # Pixel 3: [0, 0, 0] (Black)
    # Pixel 4: [128, 128, 128] (Gray)
    img = np.array([
        [[10, 20, 30], [255, 0, 127]],
        [[0, 0, 0], [128, 128, 128]]
    ], dtype=np.uint8)
    return img

def test_convert_to_negative_basic_conversion(sample_image):
    """Test the conversion of a sample image to its negative."""
    # Expected calculation: [255, 255, 255] - original_pixel
    # Pixel 1: [255-10, 255-20, 255-30] = [245, 235, 225]
    # Pixel 2: [255-255, 255-0, 255-127] = [0, 255, 128]
    # Pixel 3: [255-0, 255-0, 255-0] = [255, 255, 255]
    # Pixel 4: [255-128, 255-128, 255-128] = [127, 127, 127]
    expected_img = np.array([
        [[245, 235, 225], [0, 255, 128]],
        [[255, 255, 255], [127, 127, 127]]
    ], dtype=np.uint8)

    result_img = convert_to_negative(sample_image.copy())
    
    assert isinstance(result_img, np.ndarray)
    assert np.array_equal(result_img, expected_img)

def test_convert_to_negative_all_white_input():
    """Test case where the input image is entirely white (255, 255, 255)."""
    white_img = np.full((2, 2, 3), [255, 255, 255], dtype=np.uint8)
    
    # Expected: [255, 255, 255] - [255, 255, 255] = [0, 0, 0]
    expected_img = np.full((2, 2, 3), [0, 0, 0], dtype=np.uint8)
    
    result_img = convert_to_negative(white_img.copy())
    
    assert np.array_equal(result_img, expected_img)

def test_convert_to_negative_all_black_input():
    """Test case where the input image is entirely black (0, 0, 0)."""
    black_img = np.full((2, 2, 3), [0, 0, 0], dtype=np.uint8)
    
    # Expected: [255, 255, 255] - [0, 0, 0] = [255, 255, 255]
    expected_img = np.full((2, 2, 3), [255, 255, 255], dtype=np.uint8)
    
    result_img = convert_to_negative(black_img.copy())
    
    assert np.array_equal(result_img, expected_img)