from cv2 import COLOR_BGR2GRAY, cvtColor, imread, imshow, waitKey
import pytest
import numpy as np
from source_module import median_filter

@pytest.fixture
def sample_gray_image():
    """Fixture to create a small, simple 2D numpy array representing a grayscale image."""
    # A 5x5 image for testing, ensuring borders are handled
    # Values are chosen such that the median calculation is predictable.
    img = np.array([
        [1, 1, 1, 1, 1],
        [1, 5, 9, 5, 1],
        [1, 9, 10, 9, 1],
        [1, 5, 9, 5, 1],
        [1, 1, 1, 1, 1]
    ], dtype=np.int8)
    return img

def test_median_filter_basic_operation(sample_gray_image):
    """
    Tests the median_filter function with a standard mask size (mask=3) on a simple image.
    The center element (2, 2) should be calculated based on the 3x3 neighborhood.
    """
    gray_img = sample_gray_image
    mask_size = 3
    
    # bd = int(3 / 2) = 1
    # The loop runs for i in range(1, 5 - 1) -> i = 1, 2, 3
    # j in range(1, 5 - 1) -> j = 1, 2, 3
    
    # Test center element (i=2, j=2)
    # Neighborhood:
    # [[5, 9, 5],
    #  [9, 10, 9],
    #  [5, 9, 5]]
    # Flattened: [5, 9, 5, 9, 10, 9, 5, 9, 5]
    # Sorted: [5, 5, 5, 5, 9, 9, 9, 9, 10]
    # mask = 3. (mask*mask)/2 + 1 = (9)/2 + 1 = 4 + 1 = 5.
    # Index 5 in sorted list (0-indexed): 9
    
    expected_center_value = 9
    
    result_img = median_filter(gray_img, mask=mask_size)
    
    # Check if the calculated center value is correct
    assert result_img[2, 2] == expected_center_value
    
    # Check border elements (should remain 0 as initialized by zeros_like)
    assert result_img[0, 0] == 0
    assert result_img[4, 4] == 0

def test_median_filter_with_larger_mask(sample_gray_image):
    """
    Tests the median_filter function with a larger mask size (mask=5) on a simple image.
    """
    gray_img = sample_gray_image
    mask_size = 5
    
    # bd = int(5 / 2) = 2
    # The loop runs for i in range(2, 5 - 2) -> i = 2
    # j in range(2, 5 - 2) -> j = 2
    
    # Test center element (i=2, j=2)
    # Neighborhood (5x5 centered at (2,2)):
    # [[1, 1, 1, 1, 1],
    #  [1, 5, 9, 5, 1],
    #  [1, 9, 10, 9, 1],
    #  [1, 5, 9, 5, 1],
    #  [1, 1, 1, 1, 1]]
    # Flattened size = 25.
    # Values: 1 (16 times), 5 (4 times), 9 (4 times), 10 (1 time)
    # Sorted: 1 (16 times), 5 (4 times), 9 (4 times), 10 (1 time)
    # mask = 5. (mask*mask)/2 + 1 = (25)/2 + 1 = 12 + 1 = 13.
    # Index 13 in sorted list (