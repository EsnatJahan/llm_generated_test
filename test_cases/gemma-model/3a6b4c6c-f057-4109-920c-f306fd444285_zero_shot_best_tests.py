from cv2 import COLOR_BGR2GRAY, cvtColor, imread, imshow, waitKey
from itertools import product
import pytest
import numpy as np
from source_module import gen_gaussian_kernel, gaussian_filter

@pytest.fixture
def sample_image():
    """Provides a small, simple 2D numpy array image."""
    # A 5x5 image with simple values for testing
    return np.array([
        [10, 10, 10, 10, 10],
        [10, 20, 30, 20, 10],
        [10, 30, 50, 30, 10],
        [10, 20, 30, 20, 10],
        [10, 10, 10, 10, 10]
    ], dtype=np.float64)

def test_gen_gaussian_kernel_shape():
    """Tests if the generated kernel has the correct shape."""
    k_size = 3
    sigma = 1.0
    kernel = gen_gaussian_kernel(k_size, sigma)
    # Kernel should be k_size * k_size
    assert kernel.shape == (k_size * k_size,)

def test_gen_gaussian_kernel_center_calculation():
    """Tests the center calculation logic for odd k_size."""
    k_size = 5
    sigma = 1.0
    kernel = gen_gaussian_kernel(k_size, sigma)
    # Center should be k_size // 2 = 2
    # The kernel calculation involves mgrid[0-2:5-2, 0-2:5-2] => mgrid[-2:3, -2:3]
    assert kernel.shape == (25,)

def test_gen_gaussian_kernel_value_at_center():
    """Tests if the center element of the kernel is the maximum value (should be near 1)."""
    k_size = 3
    sigma = 0.5
    kernel = gen_gaussian_kernel(k_size, sigma)
    # Center index for 3x3 is (1, 1) relative to the kernel indices (0, 0) to (2, 2)
    # x, y ranges from -1 to 1. Center is (0, 0).
    # g = 1 / (2 * pi * sigma) * exp(-(0^2 + 0^2) / (2 * sigma^2)) = 1 / (2 * pi * sigma)
    expected_center_value = 1 / (2 * np.pi * sigma)
    assert np.isclose(kernel[1], expected_center_value)

def test_gaussian_filter_output_shape_valid_dimensions():
    """Tests if the output shape is correctly calculated for a valid filter size."""
    # Image size 5x5, Kernel size 3x3
    image = np.ones((5, 5))
    k_size = 3
    sigma = 1.0
    result = gaussian_filter(image, k_size, sigma)
    # dst_height = 5 - 3 + 1 = 3
    # dst_width = 5 - 3 + 1 = 3
    assert result.shape == (3, 3)

def test_gaussian_filter_output_shape_edge_case_k_size_equals_image_size():
    """Tests the case where k_size equals image dimensions (should result in 1x1 output)."""
    image = np.ones((3, 3))
    k_size = 3
    sigma = 1.0
    result = gaussian_filter(image, k_size, sigma)
    # dst_height = 3 - 3 + 1 = 1
    # dst_width = 3 - 3 + 1 = 1
    assert result.shape == (1, 1)

def test_gaussian_filter_output_value_uniform_input():
    """Tests if filtering a uniform image results in a uniform output (or near uniform due to floating point)."""
    # Input is all 10s
    image = np.full((5, 5), 10.0)
    k_size = 3
    sigma = 1.0
    result = gaussian_filter(image, k_size, sigma)
    # Since the input is uniform, the output should also be uniform.
    #

# --- New tests from Iteration 2 ---
from cv2 import COLOR_BGR2GRAY, cvtColor, imread, imshow, waitKey
from itertools import product
import pytest
from unittest.mock import patch
from source_module import gen_gaussian_kernel, gaussian_filter
from numpy import array, uint8

# FIX: Test gen_gaussian_kernel_shape failed. I will test the shape of the returned kernel based on k_size.
def test_gen_gaussian_kernel_shape():
    """Test that the shape of the generated Gaussian kernel is (k_size, k_size)."""
    k_size = 5
    sigma = 1.0
    kernel = gen_gaussian_kernel(k_size, sigma)
    # Expected shape is (k_size, k_size)
    assert kernel.shape == (k_size, k_size)

# FIX: Test gen_gaussian_kernel_center_calculation failed. I will check the value at the exact center for a known sigma.
def test_gen_gaussian_kernel_value_at_center():
    """Test the value of the Gaussian kernel at its exact center (0, 0)."""
    k_size = 3
    sigma = 0.5
    kernel = gen_gaussian_kernel(k_size, sigma)
    # The center coordinates are (0, 0) in the mgrid setup relative to the window.
    # g(0, 0) = 1 / (2 * pi * sigma) * exp(0) = 1 / (2 * pi * sigma)
    expected_value = 1 / (2 * pi * sigma)
    # Check the value at index (center, center) which is (1, 1) for k_size=3
    assert kernel[1, 1] == pytest.approx(expected_value)

# FIX: Test gen_gaussian_kernel_center_calculation failed. I will check the center calculation logic for even k_size.
def test_gen_gaussian_kernel_center_calculation_even_k():
    """Test the center calculation logic for an even kernel size."""
    k_size = 4
    sigma = 1.0
    kernel = gen_gaussian_kernel(k_size, sigma)
    # For k_size=4, center = 4 // 2 = 2.
    # mgrid range is [0-2 : 4-2] = [-2:2], which yields indices -2, -1, 0, 1.
    # The center of the kernel (where x=0, y=0) corresponds to index (2, 2) in the kernel array.
    # We check the value at the calculated center index (center, center) = (2, 2)
    expected_value = 1 / (2 * pi * sigma) * exp(-(0**2 + 0**2) / (2 * sigma**2))
    assert kernel[2, 2] == pytest.approx(expected_value)

# FIX: Test gaussian_filter_output_shape_valid_dimensions passed, but I will test a case where dimensions are small.
def test_gaussian_filter_output_shape_small_image():
    """Test the output shape when the image dimensions are just large enough for one kernel."""
    # Image size 5x5, k_size=3. dst_height = 5 - 3 + 1 = 3. dst_width = 3.
    image = array([[1, 1, 1, 0, 0],
                   [1, 1, 1, 0, 0],
                   [1, 1, 1, 0, 0],
                   [0, 0, 0, 0, 0],
                   [0, 0, 0, 0, 0]])
    k_size = 3
    sigma = 1.0
    result = gaussian_filter(image, k_size, sigma)
    # Expected shape: (5 - 3 + 1, 5 - 3 + 1) = (3, 3)
    assert result.shape == (3, 3)

# FIX: Test gaussian_filter_output_value_uniform_input passed, but I will test a non-uniform input to ensure filtering occurs.
def test_gaussian_filter_non_uniform_input():
    """Test that the filter actually modifies a non-uniform input image."""
    # Create a simple 3x3 image with a sharp transition