from itertools import product
import pytest
import numpy as np
from source_module import gen_gaussian_kernel, gaussian_filter

# Mocking cv2 and numpy dependencies if they are not available in the test environment
# Since the source code imports cv2 and numpy, we need to mock them or ensure they are available.
# For this test, we will assume numpy is available and mock cv2 functions if necessary,
# but since the logic relies heavily on numpy operations, we will focus on testing the math logic
# assuming standard numpy behavior.

# Mocking cv2 imports as they are not used in the core logic being tested (gen_gaussian_kernel, gaussian_filter)
# We need to mock the image structure (numpy array) for gaussian_filter.

@pytest.fixture
def sample_image():
    """Provides a simple 2D numpy array image."""
    # A 5x5 image with simple values
    return np.array([
        [10, 10, 10, 10, 10],
        [10, 20, 30, 20, 10],
        [10, 30, 50, 30, 10],
        [10, 20, 30, 20, 10],
        [10, 10, 10, 10, 10]
    ], dtype=np.uint8)

def test_gen_gaussian_kernel_size_3_sigma_1():
    """Tests gen_gaussian_kernel with k_size=3 and sigma=1."""
    k_size = 3
    sigma = 1.0
    kernel = gen_gaussian_kernel(k_size, sigma)
    
    # Expected calculation for k_size=3, sigma=1:
    # center = 1
    # x, y range from -1 to 1 (i.e., [-1, 0, 1])
    # g = 1 / (2 * pi * 1) * exp(-(x^2 + y^2) / 2)
    
    # Values at (0, 0): 1 / (2*pi) * exp(0) = 1 / (2*pi) approx 0.15915
    # Values at (1, 0) or (0, 1): 1 / (2*pi) * exp(-1/2) approx 0.09189
    # Values at (1, 1): 1 / (2*pi) * exp(-2/2) = 1 / (2*pi) * exp(-1) approx 0.05846
    
    expected_center = 1 / (2 * np.pi)
    expected_off_center = (1 / (2 * np.pi)) * np.exp(-0.5)
    expected_corner = (1 / (2 * np.pi)) * np.exp(-1.0)

    assert isinstance(kernel, np.ndarray)
    assert kernel.shape == (3, 3)
    
    # Check center element (x=0, y=0)
    assert np.isclose(kernel[1, 1], expected_center)
    # Check edge element (x=1, y=0)
    assert np.isclose(kernel[0, 1], expected_off_center)
    # Check corner element (x=1, y=1)
    assert np.isclose(kernel[0, 0], expected_corner)


def test_gen_gaussian_kernel_size_1():
    """Tests gen_gaussian_kernel with k_size=1 (should return a single value)."""
    k_size = 1
    sigma = 2.0
    kernel = gen_gaussian_kernel(k_size, sigma)
    
    # center = 0
    # x, y range from 0 to 0 (i.e., [0])
    # g = 1 / (2 * pi * 2) * exp(-(0 + 0) / (2 * 4)) = 1 / (4 * pi)
    expected_value = 1 / (4 * np.pi)
    
    assert isinstance(kernel, np.ndarray)
    assert kernel.shape == (1, 1)
    assert np.isclose(kernel[0, 0], expected_value)