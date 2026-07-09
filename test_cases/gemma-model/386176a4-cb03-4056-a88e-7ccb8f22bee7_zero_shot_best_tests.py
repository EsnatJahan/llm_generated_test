import pytest
from source_module import dodecahedron_surface_area, dodecahedron_volume

def test_dodecahedron_surface_area_positive_integer():
    """Tests the surface area calculation with a positive integer edge length."""
    expected_area = 516.1432201766901
    result = dodecahedron_surface_area(5)
    assert result == expected_area

def test_dodecahedron_surface_area_positive_float():
    """Tests the surface area calculation with a positive float edge length."""
    # Using a value different from doctests to ensure calculation works for floats
    edge = 2.0
    # Calculation check: 3 * ((25 + 10 * (5**(1/2)))**(1/2)) * (2**2)
    expected_area = 3 * ((25 + 10 * (5**0.5)) ** 0.5) * (2**2)
    result = dodecahedron_surface_area(edge)
    assert result == pytest.approx(expected_area)

def test_dodecahedron_surface_area_known_value_10():
    """Tests the surface area calculation using the known value for edge=10."""
    expected_area = 2064.5728807067603
    result = dodecahedron_surface_area(10)
    assert result == expected_area

def test_dodecahedron_surface_area_zero_edge():
    """Tests that a zero edge length raises a ValueError."""
    with pytest.raises(ValueError, match="Length must be a positive."):
        dodecahedron_surface_area(0)

def test_dodecahedron_surface_area_negative_edge():
    """Tests that a negative edge length raises a ValueError."""
    with pytest.raises(ValueError, match="Length must be a positive."):
        dodecahedron_surface_area(-1)

def test_dodecahedron_surface_area_non_integer_input():
    """Tests that the function correctly handles float inputs (as per type hint float)."""
    # The implementation checks `not isinstance(edge, int)`.
    # Based on the source code: `if edge <= 0 or not isinstance(edge, int):`
    # This means if edge is a float, it should raise ValueError.
    with pytest.raises(ValueError, match="Length must be a positive."):
        dodecahedron_surface_area(5.5)

def test_dodecahedron_volume_positive_integer():
    """Tests the volume calculation with a positive integer edge length."""
    expected_volume = 957.8898700780791
    result = dodecahedron_volume(5)
    assert result == expected_volume

def test_dodecahedron_volume_positive_float():
    """Tests the volume calculation with a positive float edge length."""
    # Using a value different from doctests to ensure calculation works for floats
    edge = 1.0
    # Calculation check: ((15 + (7 * (5**(1/2)))) / 4) * (1**3)
    expected_volume = ((15 + (7 * (5**0.5))) / 4) * (1**3)
    result = dodecahedron_volume(edge)
    assert result == pytest.approx(expected_volume)

def test_dodecahedron_volume_known_value_10():
    """Tests the volume calculation using the known value for edge=10."""
    expected_volume = 7663.118960624633
    result = dodecahedron_volume(10)
    assert result == expected_volume

def test_dodecahedron_volume_zero_edge():
    """Tests that a zero edge length raises a ValueError."""
    with pytest.raises(ValueError, match="Length must be a positive."):
        dodecahedron_volume(0)

def test_dodecahedron_volume_negative_edge():
    """Tests that a negative edge length raises a ValueError."""
    with pytest.raises(ValueError, match="Length must be a positive."):
        dodecahedron_volume(-1)