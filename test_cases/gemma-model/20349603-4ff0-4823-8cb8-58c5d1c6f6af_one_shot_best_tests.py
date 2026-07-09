import pytest
from scipy.constants import g
from source_module import terminal_velocity

def test_terminal_velocity_doc_test_case_1():
    """Tests terminal_velocity with inputs matching the first doctest example."""
    expected_value = 1.3031197996044768
    result = terminal_velocity(1, 25, 0.6, 0.77)
    assert result == pytest.approx(expected_value)

def test_terminal_velocity_doc_test_case_2():
    """Tests terminal_velocity with inputs matching the second doctest example."""
    expected_value = 1.9467947148674276
    result = terminal_velocity(2, 100, 0.45, 0.23)
    assert result == pytest.approx(expected_value)

def test_terminal_velocity_doc_test_case_3():
    """Tests terminal_velocity with inputs matching the third doctest example."""
    expected_value = 4.428690551393267
    result = terminal_velocity(5, 50, 0.2, 0.5)
    assert result == pytest.approx(expected_value)

def test_terminal_velocity_positive_inputs():
    """Tests terminal_velocity with standard positive physical parameters."""
    # Test case derived from the formula: Vt = ((2 * m * g) / (p * A * Cd))^0.5
    mass = 10.0
    density = 1000.0  # Water density approximation
    area = 0.1
    drag_coefficient = 0.5
    
    # Expected calculation: ((2 * 10 * g) / (1000 * 0.1 * 0.5))^0.5
    # Using g from scipy.constants
    expected_value = ((2 * mass * g) / (density * area * drag_coefficient)) ** 0.5
    
    result = terminal_velocity(mass, density, area, drag_coefficient)
    assert result == pytest.approx(expected_value)

def test_terminal_velocity_boundary_mass_zero():
    """Tests that a mass of zero raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        terminal_velocity(0, 100, 0.1, 0.5)
    assert "mass, density, area and the drag coefficient all need to be positive" in str(excinfo.value)

def test_terminal_velocity_boundary_density_zero():
    """Tests that a density of zero raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        terminal_velocity(1, 0, 0.1, 0.5)
    assert "mass, density, area and the drag coefficient all need to be positive" in str(excinfo.value)

def test_terminal_velocity_boundary_area_zero():
    """Tests that an area of zero raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        terminal_velocity(1, 100, 0, 0.5)
    assert "mass, density, area and the drag coefficient all need to be positive" in str(excinfo.value)

def test_terminal_velocity_boundary_drag_coefficient_zero():
    """Tests that a drag coefficient of zero raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        terminal_velocity(1, 100, 0.1, 0)
    assert "mass, density, area and the drag coefficient all need to be positive" in str(excinfo.value)

def test_terminal_velocity_negative_mass():
    """Tests that negative mass raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        terminal_velocity(-5, 50, 0.2, 0.5)
    assert "mass, density, area and the drag coefficient all need to be positive" in str(excinfo.value)

def test_terminal_velocity_negative_density():
    """Tests that negative density raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        terminal_velocity(5, -50, 0.2, 0.5)