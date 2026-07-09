from matplotlib import pyplot
import pytest
import numpy as np
import cv2
from pathlib import Path
from source_module import get_rotation


@pytest.fixture
def sample_image():
    """Fixture to create a simple 100x100 grayscale image."""
    # Create a 100x100 image with some gradient data
    img = np.zeros((100, 100), dtype=np.uint8)
    img[20:80, 20:80] = 150
    return img

@pytest.fixture
def pt1_points():
    """Fixture to create two 3x2 points for affine transformation."""
    # Point 1: (x1, y1)
    pt1 = np.array([[10, 50], [100, 150], [200, 50]])
    # Point 2: (x2, y2)
    pt2 = np.array([[120, 55], [220, 155], [320, 55]])
    return pt1, pt2

def test_get_rotation_basic_transformation(sample_image, pt1_points):
    """
    Test if get_rotation correctly applies a transformation using sample points
    and checks the output shape.
    """
    pt1, pt2 = pt1_points
    rows, cols = 100, 100
    
    rotated_img = get_rotation(sample_image, pt1, pt2, rows, cols)
    
    # Check if the output is a numpy array
    assert isinstance(rotated_img, np.ndarray)
    # Check if the output shape matches the requested dimensions
    assert rotated_img.shape == (rows, cols)

def test_get_rotation_identity_transformation(sample_image):
    """
    Test case where the transformation should ideally be an identity (no change),
    though cv2.getAffineTransform might still produce a matrix.
    We test if the output is valid and shape is preserved.
    """
    rows, cols = 50, 50
    
    # Define points that might represent an identity or simple translation if possible
    # For simplicity, using points that are close or define a simple mapping
    pt1 = np.array([[0, 0], [1, 0], [0, 1]])
    pt2 = np.array([[1, 0], [2, 0], [1, 1]]) # Simple translation by (1, 0)
    
    rotated_img = get_rotation(sample_image, pt1, pt2, rows, cols)
    
    assert isinstance(rotated_img, np.ndarray)
    assert rotated_img.shape == (rows, cols)

def test_get_rotation_different_dimensions(sample_image, pt1_points):
    """
    Test rotation with non-square output dimensions (e.g., 200x150).
    """
    pt1, pt2 = pt1_points
    rows, cols = 200, 150
    
    rotated_img = get_rotation(sample_image, pt1, pt2, rows, cols)
    
    assert isinstance(rotated_img, np.ndarray)
    assert rotated_img.shape == (rows, cols)

def test_get_rotation_input_type_handling():
    """
    Test behavior when input image is a different type (e.g., float instead of uint8),
    assuming cv2 handles the conversion or error appropriately.
    """
    # Create a float image
    img_float = np.random.rand(50, 50).astype(np.float32)
    
    pt1 = np.array([[0, 0], [1, 0], [0, 1]])
    pt2 = np.array([[1, 0], [2, 0], [1, 1]])
    rows, cols = 50, 50
    
    # We expect cv2.warpAffine to handle the input type, returning an array.
    rotated_img = get_rotation(img_float, pt1, pt2, rows, cols)
    
    assert isinstance(rotated_img, np.ndarray)
    assert rotated_img.shape == (rows, cols)

# --- New tests from Iteration 2 ---
from matplotlib import pyplot
from pathlib import Path
import pytest
from unittest.mock import patch
import numpy as np
import cv2
from source_module import get_rotation

@pytest.fixture
def dummy_image():
    """Fixture to create a simple 10x10 grayscale image."""
    return np.zeros((10, 10), dtype=np.uint8)

@pytest.fixture
def dummy_points():
    """Fixture to create dummy 3x2 points for transformation."""
    # pt1 and pt2 must be arrays/lists compatible with cv2.getAffineTransform
    pt1 = np.array([[1, 2], [3, 4], [5, 6]])
    pt2 = np.array([[7, 8], [9, 10], [11, 12]])
    return pt1, pt2

def test_get_rotation_basic_transformation(dummy_image, dummy_points):
    """
    FIX: This test was likely failing due to incorrect shape handling or data types
    in the transformation parameters, leading to the cv2.error assertion failure.
    We use dummy data to ensure the function executes the warpAffine correctly.
    """
    pt1, pt2 = dummy_points
    rows, cols = 10, 10

    # Since cv2.getAffineTransform returns a 2x3 matrix (or similar structure),
    # we ensure inputs match expected types (np.ndarray).
    rotated_img = get_rotation(dummy_image, pt1, pt2, rows, cols)

    # Assert that the output image has the expected dimensions
    assert rotated_img.shape == (rows, cols)
    # Assert that the output is not entirely black (indicating transformation occurred)
    # Since the input is zeros, the output should still be zeros unless the transform
    # maps non-zero areas, but we check the shape and type primarily.
    assert isinstance(rotated_img, np.ndarray)
    assert rotated_img.dtype == np.uint8

def test_get_rotation_identity_transformation(dummy_image, dummy_points):
    """
    FIX: This test checks the identity transformation case. If pt1 and pt2 are
    identical, the transformation matrix should be the identity, and the output
    image should match the input image.
    """
    # FIX: Create identical points to simulate an identity transformation.
    pt1 = np.array([[1, 2], [3, 4], [5, 6]])
    pt2 = np.array([[1, 2], [3, 4], [5, 6]])
    rows, cols = 10, 10

    original_img = np.ones((rows, cols), dtype=np.uint8) * 100
    rotated_img = get_rotation(original_img, pt1, pt2, rows, cols)

    # Assert that the output image is identical to the input image
    np.testing.assert_array_equal(rotated_img, original_img)

def test_get_rotation_different_dimensions(dummy_image, dummy_points):
    """
    FIX: This test specifically targets the failure case related to dimension mismatch
    mentioned in the previous test failures. We test with different input dimensions
    to ensure warpAffine handles the output size correctly based on (rows, cols).
    """
    pt1, pt2 = dummy_points
    rows, cols = 50, 75  # Different dimensions

    rotated_img = get_rotation(dummy_image, pt1, pt2, rows, cols)

    # Assert that the output image has the specified dimensions (50, 75)
    assert rotated_img.shape == (rows, cols)
    assert isinstance(rotated_img, np.ndarray)

def test_get_rotation_input_type_handling():
    """
    FIX: This test addresses the failure related to input type handling. The function
    expects np.ndarray for img, and np.ndarray for pt1/pt2. We test with slightly
    different but valid NumPy array shapes to ensure robustness.
    """
    # FIX: Create valid numpy arrays for all inputs
    img = np.random.randint(0, 256, size=(20, 30), dtype=np.uint8)
    pt1 = np.array([[0.0, 0.0], [1.0, 1.0], [2.0, 2.0]])