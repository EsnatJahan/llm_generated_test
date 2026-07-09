import pytest
from source_module import minkowski_distance

def test_minkowski_distance_order_one_manhattan():
    """Tests Minkowski distance for order=1 (Manhattan distance) based on doctest."""
    point_a = [1.0, 1.0]
    point_b = [2.0, 2.0]
    expected_distance = 2.0
    assert minkowski_distance(point_a, point_b, 1) == expected_distance

def test_minkowski_distance_order_two_euclidean():
    """Tests Minkowski distance for order=2 (Euclidean distance) based on doctest."""
    point_a = [1.0, 2.0, 3.0, 4.0]
    point_b = [5.0, 6.0, 7.0, 8.0]
    expected_distance = 8.0
    assert minkowski_distance(point_a, point_b, 2) == expected_distance

def test_minkowski_distance_order_three_with_numpy_check():
    """Tests Minkowski distance for order=3, checking against expected behavior implied by numpy doctest."""
    # Based on the doctest: bool(np.isclose(5.0, minkowski_distance([5.0], [0.0], 3))) is True
    point_a = [5.0]
    point_b = [0.0]
    # Calculation: (|5-0|^3)^(1/3) = 5^1 = 5.0
    expected_distance = 5.0
    assert minkowski_distance(point_a, point_b, 3) == pytest.approx(expected_distance)

def test_minkowski_distance_higher_dimension_order_two():
    """Tests a higher dimensional case with order=2."""
    point_a = [0.0, 0.0, 0.0]
    point_b = [3.0, 4.0, 0.0]
    # Expected: sqrt((3-0)^2 + (4-0)^2 + (0-0)^2) = sqrt(9 + 16) = sqrt(25) = 5.0
    expected_distance = 5.0
    assert minkowski_distance(point_a, point_b, 2) == pytest.approx(expected_distance)

def test_minkowski_distance_negative_order_raises_value_error():
    """Tests that a negative order raises a ValueError."""
    with pytest.raises(ValueError, match="The order must be greater than or equal to 1."):
        minkowski_distance([1.0], [2.0], -1)

def test_minkowski_distance_unequal_dimensions_raises_value_error():
    """Tests that points with different dimensions raise a ValueError."""
    point_a = [1.0, 2.0]
    point_b = [1.0]
    with pytest.raises(ValueError, match="Both points must have the same dimension."):
        minkowski_distance(point_a, point_b, 2)

def test_minkowski_distance_zero_dimension_points():
    """Tests case where both points are empty lists (should technically pass dimension check if order >= 1)."""
    # If both are empty, zip yields nothing, sum is 0, 0**(1/order) is 0.
    point_a = []
    point_b = []
    assert minkowski_distance(point_a, point_b, 2) == 0.0