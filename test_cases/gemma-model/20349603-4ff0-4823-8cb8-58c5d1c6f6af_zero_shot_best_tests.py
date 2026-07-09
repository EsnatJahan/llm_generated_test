import pytest
from source_module import terminal_velocity
from scipy.constants import g

def test_terminal_velocity_normal_case_1():
    """Test terminal_velocity with inputs matching the first doctest example."""
    expected_value = 1.3031197996044768
    result = terminal_velocity(1, 25, 0.6, 0.77)
    assert result == pytest.approx(expected_value)

def test_terminal_velocity_normal_case_2():
    """Test terminal_velocity with inputs matching the second doctest example."""
    expected_value = 1.9467947148674276
    result = terminal_velocity(2, 100, 0.45, 0.23)
    assert result == pytest.approx(expected_value)

def test_terminal_velocity_normal_case_3():
    """Test terminal_velocity with inputs matching the third doctest example."""
    expected_value = 4.428690551393267
    result = terminal_velocity(5, 50, 0.2, 0.5)
    assert result == pytest.approx(expected_value)

def test_terminal_velocity_zero_mass_raises_value_error():
    """Test that a non-positive mass raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        terminal_velocity(0, 50, 0.2, 0.5)
    assert "mass, density, area and the drag coefficient all need to be positive" in str(excinfo.value)

def test_terminal_velocity_negative_mass_raises_value_error():
    """Test that a negative mass raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        terminal_velocity(-5, 50, 0.2, 0.5)
    assert "mass, density, area and the drag coefficient all need to be positive" in str(excinfo.value)

def test_terminal_velocity_zero_density_raises_value_error():
    """Test that a zero density raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        terminal_velocity(1, 0, 0.6, 0.77)
    assert "mass, density, area and the drag coefficient all need to be positive" in str(excinfo.value)

def test_terminal_velocity_negative_density_raises_value_error():
    """Test that a negative density raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        terminal_velocity(1, -20, 0.6, 0.77)
    assert "mass, density, area and the drag coefficient all need to be positive" in str(excinfo.value)

def test_terminal_velocity_zero_area_raises_value_error():
    """Test that a zero area raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        terminal_velocity(1, 50, 0, 0.77)
    assert "mass, density, area and the drag coefficient all need to be positive" in str(excinfo.value)

def test_terminal_velocity_negative_area_raises_value_error():
    """Test that a negative area raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        terminal_velocity(1, 50, -0.2, 0.5)
    assert "mass, density, area and the drag coefficient all need to be positive" in str(excinfo.value)

def test_terminal_velocity_zero_drag_coefficient_raises_value_error():
    """Test that a zero drag coefficient raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        terminal_velocity(1, 50, 0.2, 0)
    assert "mass, density, area and the drag coefficient all need to be positive" in str(excinfo.value)

def test_terminal_velocity_negative_drag_coefficient_raises_value_error():
    """Test that a negative drag coefficient raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        terminal_velocity(1, 50, 0.2, -2)