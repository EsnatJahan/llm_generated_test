import pytest
import math
from source_module import distance, nearest_neighbor

def test_distance_basic_2d():
    """Test the distance calculation between two 2D vectors."""
    x = (0, 0)
    y = (3, 4)
    # Expected distance: sqrt((3-0)^2 + (4-0)^2) = sqrt(9 + 16) = sqrt(25) = 5.0
    expected = 5.0
    assert distance(x, y) == pytest.approx(expected)

def test_distance_3d():
    """Test the distance calculation between two 3D vectors."""
    x = (1, 1, 1)
    y = (4, 5, 6)
    # Expected distance: sqrt((4-1)^2 + (5-1)^2 + (6-1)^2) = sqrt(3^2 + 4^2 + 5^2) = sqrt(9 + 16 + 25) = sqrt(50)
    expected = math.sqrt(50)
    assert distance(x, y) == pytest.approx(expected)

def test_distance_identical_vectors():
    """Test distance when vectors are identical (distance should be 0)."""
    x = (10, -5)
    y = (10, -5)
    expected = 0.0
    assert distance(x, y) == pytest.approx(expected)

def test_distance_1d():
    """Test distance calculation for 1D vectors."""
    x = (5,)
    y = (2,)
    # Expected distance: sqrt((2-5)^2) = sqrt((-3)^2) = 3.0
    expected = 3.0
    assert distance(x, y) == pytest.approx(expected)

def test_distance_mismatched_lengths_raises_assertion_error():
    """Test that distance raises an AssertionError if vector lengths do not match."""
    x = (1, 2)
    y = (1, 2, 3)
    with pytest.raises(AssertionError, match="The vector must have same length"):
        distance(x, y)

def test_nearest_neighbor_simple_case():
    """Test nearest_neighbor with a simple training set where the nearest neighbor is obvious."""
    x = (1, 1)
    tSet = {
        (0, 0): (10, 10),  # Distance = sqrt(2) approx 1.414
        (3, 3): (1, 1),    # Distance = sqrt(2) approx 1.414
        (5, 5): (50, 50)   # Distance = sqrt(16 + 16) = sqrt(32) approx 5.65
    }
    # Since distance calculation uses math.sqrt, we check which one is truly minimum.
    # Distance to (0,0) is sqrt(2)
    # Distance to (3,3) is sqrt(2)
    # The implementation iterates over tSet keys. If distances are equal, the one encountered first is kept.
    # We check if the returned value is either tSet[(0,0)] or tSet[(3,3)].
    result = nearest_neighbor(x, tSet)
    assert result in [tSet[(0, 0)], tSet[(3, 3)]]

def test_nearest_neighbor_unique_nearest():
    """Test nearest_neighbor where one neighbor is clearly closer."""
    x = (10, 10)
    tSet = {
        (0, 0): (0, 0),      # Distance = sqrt(200)
        (1, 1): (1, 1),      # Distance = sqrt(81 + 81) = sqrt(162)
        (10, 10): (100, 100) # Distance = 0
    }
    expected = (100, 100)
    assert nearest_neighbor(x, tSet) == expected

def test_nearest_neighbor_negative_coordinates():
    """Test nearest_neighbor with negative coordinates."""
    x = (-1, -1)