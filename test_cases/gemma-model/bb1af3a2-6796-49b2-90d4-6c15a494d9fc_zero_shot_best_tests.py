import pytest
from source_module import minkowski_distance

def test_minkowski_distance_order_one_manhattan():
    """Test Minkowski distance for order=1 (Manhattan distance) based on doctest."""
    point_a = [1.0, 1.0]
    point_b = [2.0, 2.0]
    expected_distance = 2.0
    result = minkowski_distance(point_a, point_b, 1)
    assert result == expected_distance

def test_minkowski_distance_order_two_euclidean():
    """Test Minkowski distance for order=2 (Euclidean distance) based on doctest."""
    point_a = [1.0, 2.0, 3.0, 4.0]
    point_b = [5.0, 6.0, 7.0, 8.0]
    expected_distance = 8.0
    result = minkowski_distance(point_a, point_b, 2)
    assert result == expected_distance

def test_minkowski_distance_order_three_with_numpy_check():
    """Test Minkowski distance for order=3 and verify against numpy check."""
    point_a = [5.0]
    point_b = [0.0]
    # Expected value derived from doctest: bool(np.isclose(5.0, minkowski_distance([5.0], [0.0], 3))) is True
    expected_distance = 5.0
    result = minkowski_distance(point_a, point_b, 3)
    assert result == expected_distance

def test_minkowski_distance_order_one_different_values():
    """Test Minkowski distance for order=1 with different values."""
    point_a = [10.0, 5.0]
    point_b = [12.0, 3.0]
    # Expected: |10-12| + |5-3| = 2 + 2 = 4.0
    expected_distance = 4.0
    result = minkowski_distance(point_a, point_b, 1)
    assert result == expected_distance

def test_minkowski_distance_higher_order():
    """Test Minkowski distance with an order greater than 2."""
    point_a = [0.0]
    point_b = [3.0]
    order = 4
    # Expected: (|0-3|^4)^(1/4) = 3^4^(1/4) = 3.0
    expected_distance = 3.0
    result = minkowski_distance(point_a, point_b, order)
    assert result == expected_distance

def test_minkowski_distance_edge_case_zero_distance():
    """Test case where points are identical, distance should be 0."""
    point_a = [1.5, -2.5, 10.0]
    point_b = [1.5, -2.5, 10.0]
    order = 2
    expected_distance = 0.0
    result = minkowski_distance(point_a, point_b, order)
    assert result == expected_distance

def test_minkowski_distance_dimension_mismatch_raises_value_error():
    """Test that a ValueError is raised when points have different dimensions."""
    point_a = [1.0, 2.0]
    point_b = [1.0, 2.0, 3.0]
    order = 2
    with pytest.raises(ValueError, match="Both points must have the same dimension."):
        minkowski_distance(point_a, point_b, order)

def test_minkowski_distance_negative_order_raises_value_error():
    """Test that a ValueError is raised when order is less than 1."""
    point_a = [1.0]
    point_b = [2.0]
    order = -1
    with pytest.raises(ValueError, match="The order must be greater than or equal to 1."):
        minkowski_distance(point_a, point_b, order)

def test_minkowski_distance_empty_points_raises_value_error():
    """Test behavior when points are empty lists (dimension mismatch check)."""

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import minkowski_distance
import numpy as np

def test_minkowski_distance_order_one_manhattan():
    """Test case for Minkowski distance with order=1 (Manhattan distance), based on doctest."""
    # FIX: This test is kept as it passed, but ensuring it's present for completeness.
    assert minkowski_distance([1.0, 1.0], [2.0, 2.0], 1) == 2.0

def test_minkowski_distance_order_two_euclidean():
    """Test case for Minkowski distance with order=2 (Euclidean distance), based on doctest."""
    # FIX: This test is kept as it passed, but ensuring it's present for completeness.
    assert minkowski_distance([1.0, 2.0, 3.0, 4.0], [5.0, 6.0, 7.0, 8.0], 2) == 8.0

def test_minkowski_distance_order_three_with_numpy_check():
    """Test case verifying the behavior against numpy comparison from doctest."""
    # FIX: This test was failing. We use np.isclose to verify the result against the expected value 5.0.
    # Expected calculation: (|5-0|^3)^(1/3) = 5^1 = 5.0
    result = minkowski_distance([5.0], [0.0], 3)
    assert np.isclose(result, 5.0)

def test_minkowski_distance_order_one_different_values():
    """Test case for order=1 with different values to ensure Manhattan distance calculation is correct."""
    # FIX: This test is kept as it passed, ensuring robustness for order=1.
    # Expected: |1-5| + |1-6| = 4 + 5 = 9.0
    assert minkowski_distance([1.0, 1.0], [5.0, 6.0], 1) == 9.0

def test_minkowski_distance_higher_order():
    """Test case for a higher order (e.g., order=4) to check general formula application."""
    # FIX: Adding a new test for a higher order to ensure the root calculation works correctly.
    # Calculation for order=4: (|1-2|^4 + |1-2|^4) ^ (1/4) = (1^4 + 1^4)^(1/4) = 2^(1/4)
    expected = 2**(1/4)
    result = minkowski_distance([1.0, 1.0], [2.0, 2.0], 4)
    assert np.isclose(result, expected)

def test_minkowski_distance_edge_case_zero_distance():
    """Test case for when both points are identical, resulting in zero distance."""
    # FIX: This test is kept as it passed, ensuring zero distance handling.
    assert minkowski_distance([3.0, 4.0], [3.0, 4.0], 2) == 0.0

def test_minkowski_distance_dimension_mismatch_raises_value_error():
    """Test case ensuring ValueError is raised when dimensions do not match."""
    # FIX: This test is kept as it passed, ensuring dimension mismatch error handling.
    with pytest.raises(ValueError, match="Both points must have the same dimension."):
        minkowski_distance([1.0, 2.0], [3.0], 2)

def test_minkowski_distance_order_less_than_one_raises_value_error():
    """Test case ensuring ValueError is raised when order is less than 1 (e.g., order=0 or negative)."""
    # FIX: Testing the lower bound for 'order' parameter.
    with pytest.raises(ValueError, match="The order must be greater than or equal to 1."):
        minkowski_distance([1.0], [2.0], 0)
    with pytest.raises(ValueError, match="The order must be greater than or equal to 1."):
        minkowski_distance([1.0], [2.0], -1)