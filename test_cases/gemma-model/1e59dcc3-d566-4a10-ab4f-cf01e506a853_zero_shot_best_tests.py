from matplotlib import pyplot
import pytest
import numpy as np
from pathlib import Path
import cv2
from source_module import get_rotation

@pytest.fixture
def sample_image():
    """Fixture to create a simple 100x100 grayscale image."""
    # Create a 100x100 image with some gradient data
    img = np.zeros((100, 100), dtype=np.uint8)
    img[20:80, 20:80] = 150
    return img

@pytest.fixture
def sample_points():
    """Fixture to create two sets of 3x2 points for affine transformation."""
    # pt1: Start points (e.g., corners of a square)
    pt1 = np.array([
        [0, 0],
        [100, 0],
        [0, 100]
    ], dtype=np.float32)
    # pt2: End points (e.g., rotated corners)
    pt2 = np.array([
        [50, 0],
        [150, 0],
        [50, 100]
    ], dtype=np.float32)
    return pt1, pt2

def test_get_rotation_basic_transformation(sample_image, sample_points):
    """
    Test the get_rotation function with standard input to ensure it performs
    a valid affine transformation and returns an image of the correct size.
    """
    pt1, pt2 = sample_points
    rows, cols = 100, 100

    # Perform the rotation
    rotated_img = get_rotation(sample_image, pt1, pt2, rows, cols)

    # Assert the output type is np.ndarray
    assert isinstance(rotated_img, np.ndarray)

    # Assert the output shape is correct (rows, cols)
    assert rotated_img.shape == (rows, cols)

    # Assert that the transformation actually occurred (the image should not be all zeros)
    # Since the transformation is non-trivial, the output should not be identical to the input
    # (unless the transformation matrix is identity, which it shouldn't be here).
    assert not np.array_equal(sample_image, rotated_img)

def test_get_rotation_identity_transformation(sample_image, sample_points):
    """
    Test the case where the transformation matrix might be close to identity,
    or test with points that result in minimal change (though cv2.getAffineTransform
    is complex, we test the boundary condition of transformation application).
    """
    # Create points that might result in an identity or near-identity transform
    # For simplicity, let's use points that map close to themselves if possible,
    # or just test a known simple case if we can derive one.
    # Since we rely on cv2, we test with points that define a simple translation/scale if possible.

    # Test with points that define a simple translation (e.g., shift by 10 pixels)
    pt1_shift = np.array([
        [0, 0],
        [100, 0],
        [0, 100]
    ], dtype=np.float32)
    pt2_shift = np.array([
        [10, 0],
        [110, 0],
        [10, 100]
    ], dtype=np.float32)

    rows, cols = 100, 100
    rotated_img = get_rotation(sample_image, pt1_shift, pt2_shift, rows, cols)

    assert rotated_img.shape == (rows, cols)
    # Check if the content has changed due to the shift
    assert not np.array_equal(sample_image, rotated_img)


def test_get_rotation_boundary_dimensions():
    """
    Test the function with very small dimensions (edge case for rows and cols).
    """
    # Small image
    img = np.ones((5, 5), dtype=np.uint8) * 50
    # Points defining a simple scale/shift
    pt1 = np.array([[0, 0], [5, 0], [0, 5]], dtype=np.float32)