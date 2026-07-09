# no tests generated

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import MagicMock
from source_module import convert_to_negative

# FIX: Since the function relies on cv2.imread and image manipulation, 
# we must mock the input image structure (a NumPy array) to test the core logic 
# of pixel inversion without needing actual OpenCV setup or file loading.

@pytest.fixture
def sample_image_3x3():
    """
    Provides a 3x3 image (H=3, W=3, 3 channels) with specific pixel values 
    to test the inversion logic.
    """
    # Create a 3x3 image where some pixels are 100 and others are 200.
    # Shape: (3, 3, 3) - Height, Width, Channels (BGR format assumed for OpenCV)
    img = [
        [[100, 50, 200], [200, 100, 50], [255, 255, 255]],
        [[0, 0, 0], [128, 128, 128], [255, 0, 0]],
        [[255, 255, 0], [0, 255, 255], [10, 10, 10]]
    ]
    # Convert list of lists to a structure that mimics a NumPy array shape for testing
    # Note: The function modifies the input image in place.
    return img

def test_convert_to_negative_basic_inversion(sample_image_3x3):
    """
    Test the core logic of convert_to_negative by applying the inversion formula 
    ([255, 255, 255] - pixel_value) to known input values.
    """
    # FIX: This test verifies the fundamental operation: [255, 255, 255] - original_pixel.
    # We must deep copy the input because the function modifies it in place.
    img_copy = [row[:] for row in sample_image_3x3]
    
    result_img = convert_to_negative(img_copy)

    # Expected calculations:
    # [100, 50, 200] -> [255-100, 255-50, 255-200] = [155, 205, 55]
    # [200, 100, 50] -> [255-200, 255-100, 255-50] = [55, 155, 205]
    # [255, 255, 255] -> [0, 0, 0]
    # [0, 0, 0] -> [255, 255, 255]
    # [128, 128, 128] -> [127, 127, 127]
    # [255, 0, 0] -> [0, 255, 255]
    # [255, 255, 0] -> [0, 0, 255]
    # [0, 255, 255] -> [255, 0, 0]
    # [10, 10, 10] -> [245, 245, 245]

    expected_result = [
        [[155, 205, 55], [55, 155, 205], [0, 0, 0]],
        [[255, 255, 255], [127, 127, 127], [0, 255, 255]],
        [[0, 0, 255], [255, 0, 0], [245, 245, 245]]
    ]
    
    assert result_img == expected_result