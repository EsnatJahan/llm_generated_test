# no tests generated

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
import numpy as np
from source_module import NearestNeighbour

# Mocking cv2.imread to return a dummy image array for testing purposes.
# We need an image shape to calculate src_w and src_h correctly.
DUMMY_IMAGE = np.zeros((100, 200, 3), dtype=np.uint8) # Height=100, Width=200, Channels=3

@pytest.fixture
def setup_nn():
    """Fixture to create a NearestNeighbour instance with known ratios."""
    # Setup: src_w=200, src_h=100
    # dst_w=100, dst_h=100
    # ratio_x = 200 / 100 = 2.0
    # ratio_y = 100 / 100 = 1.0
    nn = NearestNeighbour(DUMMY_IMAGE, 100, 100)
    nn.ratio_x = 2.0
    nn.ratio_y = 1.0
    return nn

def test_initialization_raises_value_error():
    """Test that initialization raises ValueError for negative dimensions."""
    # FIX: Test the boundary condition where destination dimensions are negative.
    with pytest.raises(ValueError, match="Destination width/height should be > 0"):
        NearestNeighbour(DUMMY_IMAGE, -100, 100)
    
    with pytest.raises(ValueError, match="Destination width/height should be > 0"):
        NearestNeighbour(DUMMY_IMAGE, 100, -100)

def test_initialization_sets_ratios_correctly(setup_nn):
    """Test that initialization correctly calculates ratio_x and ratio_y based on image size."""
    # FIX: Verify that the ratios are calculated correctly based on the dummy image size (100x200).
    # src_w = 200, src_h = 100. dst_w = 100, dst_h = 100.
    # Expected ratio_x = 200/100 = 2.0
    # Expected ratio_y = 100/100 = 1.0
    assert setup_nn.src_w == 200
    assert setup_nn.src_h == 100
    assert setup_nn.dst_w == 100
    assert setup_nn.dst_h == 100
    assert setup_nn.ratio_x == 2.0
    assert setup_nn.ratio_y == 1.0

def test_get_x_doc_test_case_1():
    """Test get_x based on the provided doctest example (ratio_x=0.5, x=4 -> result=2)."""
    # FIX: Replicating the exact behavior described in the doctest for get_x.
    nn = NearestNeighbour(DUMMY_IMAGE, 100, 100)
    nn.ratio_x = 0.5
    # Expected: int(0.5 * 4) = int(2.0) = 2
    assert nn.get_x(4) == 2

def test_get_x_boundary_case_zero():
    """Test get_x when the destination coordinate x is 0."""
    # FIX: Test the boundary condition where destination coordinate x is 0.
    nn = NearestNeighbour(DUMMY_IMAGE, 100, 100)
    nn.ratio_x = 1.5  # Example ratio
    # Expected: int(1.5 * 0) = 0
    assert nn.get_x(0) == 0

def test_get_x_boundary_case_max_index():
    """Test get_x when the destination coordinate x is the maximum possible index (dst_w - 1)."""
    # FIX: Test the boundary condition where destination coordinate x is the maximum index.
    nn = NearestNeighbour(DUMMY_IMAGE, 100, 100)
    nn.ratio_x = 2.0  # Ratio derived from DUMMY_IMAGE setup
    # dst_w = 100. Max index is 99.
    # Expected: int