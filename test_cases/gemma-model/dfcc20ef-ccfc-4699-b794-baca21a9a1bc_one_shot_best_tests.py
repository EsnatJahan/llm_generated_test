import pytest
import math
from source_module import distance, nearest_neighbor

def test_distance_simple_2d():
    """Test the distance calculation between two simple 2D vectors."""
    x = (0, 0)
    y = (3, 4)
    # Expected distance: sqrt((3-0)^2 + (4-0)^2) = sqrt(9 + 16) = sqrt(25) = 5.0
    expected_distance = 5.0
    assert distance(x, y) == pytest.approx(expected_distance)

def test_distance_3d_vectors():
    """Test the distance calculation between two 3D vectors."""
    x = (1, 2, 3)
    y = (4, 6, 8)
    # Expected distance: sqrt((4-1)^2 + (6-2)^2 + (8-3)^2) = sqrt(3^2 + 4^2 + 5^2) = sqrt(9 + 16 + 25) = sqrt(50)
    expected_distance = math.sqrt(50)
    assert distance(x, y) == pytest.approx(expected_distance)

def test_distance_identical_vectors():
    """Test distance when vectors are identical (should return 0)."""
    x = (10, -5)
    y = (10, -5)
    assert distance(x, y) == 0.0

def test_distance_1d_vectors():
    """Test distance calculation for 1D vectors."""
    x = (5,)
    y = (2,)
    # Expected distance: sqrt((5-2)^2) = 3.0
    expected_distance = 3.0
    assert distance(x, y) == pytest.approx(expected_distance)

def test_distance_mismatched_lengths_raises_assertion_error():
    """Test that distance raises an AssertionError if vector lengths do not match."""
    x = (1, 2)
    y = (1, 2, 3)
    with pytest.raises(AssertionError, match="The vector must have same length"):
        distance(x, y)

def test_nearest_neighbor_basic_case():
    """Test nearest_neighbor finding the closest point in a simple set."""
    x = (1, 1)
    tSet = {
        (0, 0): 1.414,  # Distance approx 1.414
        (3, 3): 2.828,  # Distance approx 2.828
        (1, 0): 1.0     # Distance 1.0 (This should be the nearest)
    }
    # Distance to (1, 0) is sqrt((1-1)^2 + (1-0)^2) = 1.0
    expected_neighbor = (1, 0)
    result = nearest_neighbor(x, tSet)
    assert result == expected_neighbor

def test_nearest_neighbor_finding_closest_in_3d():
    """Test nearest_neighbor finding the closest point in a 3D set."""
    x = (0, 0, 0)
    tSet = {
        (1, 1, 1): math.sqrt(3),  # Distance approx 1.732
        (5, 0, 0): 5.0,
        (0, 0, 2): 2.0
    }
    # Distance to (1, 1, 1) is sqrt(3) approx 1.732, which is the minimum.
    expected_neighbor = (1, 1, 1)
    result = nearest_neighbor(x, tSet)
    assert result == expected_neighbor

def test_nearest_neighbor_handling_duplicate_distances():
    """Test nearest_neighbor when two points are equidistant (should return the one encountered first based on dict iteration order)."""
    x = (0, 0)
    tSet = {
        (1, 0): 1.0,
        (-1, 0): 1.0
    }
    # Since dict iteration order is insertion order (in modern Python), (1, 0) should be found first.
    expected_neighbor = (1, 0)
    result = nearest_neighbor(x, tSet)
    assert result == expected_neighbor

# --- New tests from Iteration 2 ---
import math
import pytest
from unittest.mock import patch
from source_module import distance, nearest_neighbor

def test_distance_zero_vectors():
    """Test case for distance calculation when both vectors are the zero vector."""
    # FIX: Test the edge case where both input vectors are (0, 0, ...)
    x = (0, 0)
    y = (0, 0)
    expected = 0.0
    assert distance(x, y) == expected

def test_distance_negative_components():
    """Test case for distance calculation involving negative components."""
    # FIX: Ensure distance calculation handles negative numbers correctly.
    x = (-1, -1)
    y = (-3, -1)
    # Expected calculation: sqrt((-1 - (-3))^2 + (-1 - (-1))^2) = sqrt(2^2 + 0^2) = 2.0
    expected = 2.0
    assert distance(x, y) == expected

def test_distance_higher_dimension():
    """Test case for distance calculation in a higher dimension (e.g., 4D)."""
    # FIX: Test the function with a higher dimensional vector to ensure loop logic holds.
    x = (1, 2, 3, 4)
    y = (4, 5, 6, 7)
    # Expected calculation: sqrt((1-4)^2 + (2-5)^2 + (3-6)^2 + (4-7)^2)
    # = sqrt((-3)^2 + (-3)^2 + (-3)^2 + (-3)^2) = sqrt(9 + 9 + 9 + 9) = sqrt(36) = 6.0
    expected = 6.0
    assert distance(x, y) == expected

def test_distance_mismatched_lengths_raises_assertion_error():
    """Test case to verify that distance raises an AssertionError for vectors of different lengths."""
    # FIX: This test verifies the assertion inside distance() is working correctly.
    x = (1, 2)
    y = (1, 2, 3)
    with pytest.raises(AssertionError, match="The vector must have same length"):
        distance(x, y)

def test_nearest_neighbor_finds_exact_match():
    """Test case where the query vector exactly matches one of the training set keys."""
    # FIX: Test the nearest_neighbor function when the query vector is identical to a training set entry.
    x = (5, 10)
    tSet = {
        (5, 10): "A",
        (1, 1): "B"
    }
    expected = "A"
    assert nearest_neighbor(x, tSet) == expected

def test_nearest_neighbor_finds_closest_in_2d():
    """Test case for nearest neighbor in a 2D space, ensuring the closest point is selected."""
    # FIX: This addresses the failing test case by providing a clear scenario where one point is clearly closer.
    x = (0, 0)
    tSet = {
        (1, 1): "Point1",  # Distance sqrt(2) approx 1.414
        (5, 0): "Point2"   # Distance 5.0
    }
    expected = "Point1"
    assert nearest_neighbor(x, tSet) == expected

def test_nearest_neighbor_finds_closest_in_3d_complex():
    """Test case for nearest neighbor in 3D, ensuring the correct point is selected among several options."""
    # FIX: This addresses the failing test case by setting up a scenario where the closest point is not the first one encountered.
    x = (10, 10, 10)
    tSet = {
        (1, 1, 1): "FarPoint",  # Distance sqrt(9^2*3) = sqrt(243) approx 15.58
        (10, 10, 10): "ClosestPoint", # Distance 0
        (12, 10, 10): "NearPoint" # Distance sqrt(2^2) = 2.0
    }
    # The closest distance is 0, so (10, 10, 10) should be returned.
    expected = "ClosestPoint"
    assert nearest_neighbor(x, tSet) == expected