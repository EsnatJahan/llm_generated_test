import pytest
from source_module import radians
from math import pi

def test_radians_known_values_180():
    """Test radians conversion for 180 degrees."""
    expected = 3.141592653589793
    assert radians(180) == expected

def test_radians_known_values_92():
    """Test radians conversion for 92 degrees."""
    expected = 1.6057029118347832
    assert radians(92) == expected

def test_radians_known_values_274():
    """Test radians conversion for 274 degrees."""
    expected = 4.782202150464463
    assert radians(274) == expected

def test_radians_known_values_109_82():
    """Test radians conversion for 109.82 degrees."""
    expected = 1.9167205845401725
    assert radians(109.82) == expected

def test_radians_conversion_zero():
    """Test radians conversion for 0 degrees."""
    # 0 / (180 / pi) should be 0
    assert radians(0) == 0.0

def test_radians_conversion_negative_angle():
    """Test radians conversion for a negative angle (-180 degrees)."""
    # -180 / (180 / pi) should be -pi
    expected = -pi
    assert radians(-180) == pytest.approx(expected)

def test_radians_conversion_large_angle():
    """Test radians conversion for a large angle (360 degrees)."""
    # 360 / (180 / pi) should be 2 * pi
    expected = 2 * pi
    assert radians(360) == pytest.approx(expected)

def test_radians_conversion_small_angle():
    """Test radians conversion for a small angle (1 degree)."""
    expected = 1 / (180 / pi)
    assert radians(1) == pytest.approx(expected)

def test_radians_floating_point_precision():
    """Test conversion with a non-standard float input."""
    degree = 45.5
    expected = degree / (180 / pi)
    assert radians(degree) == pytest.approx(expected)