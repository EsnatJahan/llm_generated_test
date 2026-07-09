import sys
import cv2
import pytest
import numpy as np
import math
from source_module import vec_gaussian, get_slice, get_gauss_kernel, bilateral_filter, parse_args

@pytest.fixture
def sample_image():
    """Provides a small, simple 2D numpy array for image testing."""
    # A 5x5 image with values between 0 and 1
    return np.array([
        [0.1, 0.2, 0.3, 0.4, 0.5],
        [0.6, 0.7, 0.8, 0.9, 1.0],
        [0.1, 0.2, 0.3, 0.4, 0.5],
        [0.6, 0.7, 0.8, 0.9, 1.0],
        [0.1, 0.2, 0.3, 0.4, 0.5]
    ], dtype=np.float32)

@pytest.fixture
def kernel_size():
    """Provides a valid odd kernel size."""
    return 3

def test_vec_gaussian_output_shape():
    """Tests if vec_gaussian returns an array of the same shape as input."""
    img = np.array([[0.1, 0.5], [0.5, 0.9]])
    variance = 1.0
    result = vec_gaussian(img, variance)
    assert result.shape == img.shape

def test_vec_gaussian_value_check():
    """Tests if vec_gaussian produces a non-zero output for non-zero input."""
    img = np.array([[0.5]])
    variance = 1.0
    result = vec_gaussian(img, variance)
    assert result.shape == (1, 1)
    assert result[0, 0] > 0.0

def test_get_slice_normal_case(sample_image, kernel_size):
    """Tests get_slice extracts the correct region from the image."""
    # For a 5x5 image and kernel_size=3, half=1. Slice at center (2, 2)
    x, y = 2, 2
    result = get_slice(sample_image, x, y, kernel_size)
    # Expected slice: rows [1:4], cols [1:4]
    expected = np.array([
        [0.2, 0.3, 0.4],
        [0.7, 0.8, 0.9],
        [0.2, 0.3, 0.4]
    ])
    assert np.array_equal(result, expected)
    assert result.shape == (3, 3)

def test_get_slice_boundary_case(sample_image, kernel_size):
    """Tests get_slice near the boundary (top-left corner)."""
    # For a 5x5 image and kernel_size=3, half=1. Slice at (1, 1)
    x, y = 1, 1
    result = get_slice(sample_image, x, y, kernel_size)
    # Expected slice: rows [0:3], cols [0:3]
    expected = np.array([
        [0.1, 0.2, 0.3],
        [0.6, 0.7, 0.8],
        [0.1, 0.2, 0.3]
    ])
    assert np.array_equal(result, expected)
    assert result.shape == (3, 3)

def test_get_gauss_kernel_shape():
    """Tests if get_gauss_kernel returns a square array of the specified size."""
    kernel_size = 5
    spatial_variance = 1.0
    kernel = get_gauss_kernel(kernel_size, spatial_variance)
    assert kernel.shape == (kernel_size, kernel_size)

def test_get_gauss_kernel_center_value():
    """Tests if the center of the kernel has the highest value (or is calculated correctly)."""
    kernel_size = 3
    spatial_variance = 1.0
    kernel = get_gauss_kernel(kernel_size, spatial_variance)
    # The center index is (1, 1) for size