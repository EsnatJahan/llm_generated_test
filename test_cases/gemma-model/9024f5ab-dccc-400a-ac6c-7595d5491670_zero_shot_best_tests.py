import pytest
from source_module import radians
from math import pi

def test_radians_positive_angle_180():
    """Test conversion for 180 degrees, matching doctest."""
    expected = 3.141592653589793
    assert radians(180) == expected

def test_radians_positive_angle_92():
    """Test conversion for 92 degrees, matching doctest."""
    expected = 1.6057029118347832
    assert radians(92) == expected

def test_radians_positive_angle_274():
    """Test conversion for 274 degrees, matching doctest."""
    expected = 4.782202150464463
    assert radians(274) == expected

def test_radians_positive_angle_109_82():
    """Test conversion for 109.82 degrees, matching doctest."""
    expected = 1.9167205845401725
    assert radians(109.82) == expected

def test_radians_zero_degree():
    """Test conversion for 0 degrees, which should be 0 radians."""
    expected = 0.0
    assert radians(0.0) == expected

def test_radians_negative_angle():
    """Test conversion for a negative angle (-90 degrees)."""
    # radians(-90) = -90 / (180 / pi) = -pi / 2
    expected = -pi / 2
    assert radians(-90.0) == pytest.approx(expected)

def test_radians_large_angle():
    """Test conversion for a large angle (360 degrees)."""
    # radians(360) should be 2*pi
    expected = 2 * pi
    assert radians(360.0) == pytest.approx(expected)

def test_radians_small_angle():
    """Test conversion for a small angle (1 degree)."""
    # radians(1) = 1 / (180 / pi) = pi / 180
    expected = pi / 180
    assert radians(1.0) == pytest.approx(expected)

def test_radians_floating_point_input():
    """Test conversion with a general floating-point input."""
    degree = 45.5
    # Expected calculation: 45.5 / (180 / pi)
    expected = degree / (180 / pi)
    assert radians(degree) == pytest.approx(expected)

def test_radians_boundary_case_near_zero():
    """Test conversion for a very small positive angle."""
    small_degree = 1e-6
    expected = small_degree / (180 / pi)
    assert radians(small_degree) == pytest.approx(expected)