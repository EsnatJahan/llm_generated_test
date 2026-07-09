from cv2 import COLOR_BGR2GRAY, cvtColor, imread, imshow, waitKey
import pytest
import numpy as np
from source_module import median_filter

@pytest.fixture
def sample_gray_image():
    """Fixture to create a small, simple 2D numpy array representing a grayscale image."""
    # A 5x5 image for testing
    img = np.array([
        [10, 10, 10, 10, 10],
        [10, 1,  10, 10, 10],
        [10, 10, 50, 10, 10],
        [10, 10, 10, 1,  10],
        [10, 10, 10, 10, 10]
    ], dtype=np.uint8)
    return img

def test_median_filter_basic_operation(sample_gray_image):
    """Test the median filter on a simple image with a default mask size of 3."""
    # Mask size is 3, so bd = 1. The filter operates on the inner 3x3 region.
    # We check the center pixel (index 2, 2) which is 50 in the original image.
    # The 3x3 neighborhood around (2, 2) is:
    # [[10, 10, 10],
    #  [10, 50, 10],
    #  [10, 10, 10]]
    # Flattened: [10, 10, 10, 10, 50, 10, 10, 10, 10]
    # Sorted: [10, 10, 10, 10, 10, 10, 10, 10, 50]
    # Mask size is 3. (mask*mask)/2 + 1 = (3*3)/2 + 1 = 4 + 1 = 5.
    # The 5th element (index 4) in the sorted list is 10.
    
    result = median_filter(sample_gray_image)
    
    # Check the center pixel (2, 2)
    assert result[2, 2] == 10
    
    # Check a border pixel (0, 0) - should remain 0 as it's outside the loop range (bd=1)
    assert result[0, 0] == 0
    
    # Check a pixel near the edge that is processed (e.g., (1, 1))
    # Neighborhood around (1, 1):
    # [[10, 10, 10],
    #  [10, 1,  10],
    #  [10, 10, 50]]
    # Flattened: [10, 10, 10, 10, 1, 10, 10, 10, 50]
    # Sorted: [1, 10, 10, 10, 10, 10, 10, 10, 50]
    # Median index is 4 (5th element) -> 10
    assert result[1, 1] == 10


def test_median_filter_mask_size_5():
    """Test median filter with a larger mask size (mask=5)."""
    # Mask size is 5, so bd = 2. The filter operates on the inner 1x1 region (only center pixel).
    img = np.array([
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ], dtype=np.uint8)
    
    # bd = 2. Loop range for i: range(2, 3-2) = range(2, 1) -> loop does not run.
    # Wait, the loop is range(bd, gray_img.shape[0] - bd)
    # shape[0] = 3. bd = 2. range(2, 3 - 2) = range(2, 1). This loop is empty.
    
    # Let's use a larger image where bd=2 allows processing.