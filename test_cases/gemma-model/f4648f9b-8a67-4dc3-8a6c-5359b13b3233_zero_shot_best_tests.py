import pytest
from source_module import haversine_distance
from collections import namedtuple

def test_haversine_distance_known_value():
    """
    Tests haversine_distance with the coordinates provided in the doctest example
    to ensure the calculated distance matches the expected value.
    """
    point_2d = namedtuple("point_2d", "lat lon")
    SAN_FRANCISCO = point_2d(37.774856, -122.424227)
    YOSEMITE = point_2d(37.864742, -119.537521)
    expected_distance = 254352.0
    
    actual_distance = haversine_distance(*SAN_FRANCISCO, *YOSEMITE)
    
    # Asserting with a small tolerance for floating-point comparisons
    assert abs(actual_distance - expected_distance) < 1.0

def test_haversine_distance_same_point():
    """
    Tests that the distance between a point and itself is zero.
    """
    lat, lon = 40.7128, -74.0060  # New York City
    distance = haversine_distance(lat, lon, lat, lon)
    assert distance == 0.0

def test_haversine_distance_zero_distance_small_change():
    """
    Tests a very small distance between two very close points.
    """
    lat1, lon1 = 0.0, 0.0
    lat2, lon2 = 0.00001, 0.00001
    distance = haversine_distance(lat1, lon1, lat2, lon2)
    # The distance should be very small, but non-zero
    assert distance > 0.0
    assert distance < 100.0 # Should be much less than 100m

def test_haversine_distance_antipodal_points_approximate():
    """
    Tests the distance between two points that are roughly antipodal (opposite sides of the globe).
    The distance should be close to half the circumference of the Earth.
    """
    # North Pole (90, 0) and South Pole (-90, 0)
    lat1, lon1 = 90.0, 0.0
    lat2, lon2 = -90.0, 0.0
    
    # Half circumference = pi * R = pi * 6378137.0
    expected_half_circumference = math.pi * 6378137.0
    
    distance = haversine_distance(lat1, lon1, lat2, lon2)
    
    # Since the formula uses asin(h_value), for antipodal points h_value should be 1,
    # resulting in distance = 2 * R * asin(1) = 2 * R * (pi/2) = pi * R.
    # Wait, the Haversine formula calculates the shortest distance. For antipodal points,
    # the distance is half the circumference (pi * R). Let's check the implementation logic.
    # If lat1=90, lat2=-90, phi_1 = pi/2, phi_2 = -pi/2. (phi_2 - phi_1)/2 = -pi/2. sin(-pi/2) = -1.
    # This suggests the implementation might handle poles differently or the formula simplifies.
    # We rely on the formula implementation for the expected result.
    
    # For antipodal points, the distance should be approximately half the circumference.
    expected_distance = math.pi * 6378137.0
    
    assert abs(distance - expected_distance) < 1.0 # Allow small tolerance

def test_haversine_distance_equator_distance():
    """
    Tests the distance along the equator between two points.
    """
    lat1, lon1 = 0.0, 0.0
    lat2, lon2 = 0.0, 1.0  # 1 degree longitude difference
    
    # Expected distance for 1 degree longitude at the equator:
    # Distance = (1/360) * Circumference = (1/360) * 2