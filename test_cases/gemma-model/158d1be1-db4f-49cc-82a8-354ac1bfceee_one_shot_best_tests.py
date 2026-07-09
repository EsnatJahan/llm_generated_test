import pytest
from source_module import get_altitude_at_pressure

def test_get_altitude_at_pressure_known_values():
    """Tests the function against known correct values provided in documentation."""
    # Test case 1: Pressure = 100,000 Pa
    expected_1 = 105.47836610778828
    assert get_altitude_at_pressure(100_000) == pytest.approx(expected_1)

    # Test case 2: Pressure = 101,325 Pa (Sea level pressure)
    expected_2 = 0.0
    assert get_altitude_at_pressure(101_325) == expected_2

    # Test case 3: Pressure = 80,000 Pa
    expected_3 = 1855.873388064995
    assert get_altitude_at_pressure(80_000) == pytest.approx(expected_3)

def test_get_altitude_at_pressure_boundary_conditions():
    """Tests boundary conditions around the sea level pressure (101325 Pa)."""
    # Test case: Pressure exactly at sea level
    assert get_altitude_at_pressure(101_325) == 0.0

def test_get_altitude_at_pressure_above_sea_level_raises_value_error():
    """Tests that a pressure value greater than sea level pressure raises a ValueError."""
    pressure_too_high = 101_325 + 1.0
    with pytest.raises(ValueError, match="Value Higher than Pressure at Sea Level !"):
        get_altitude_at_pressure(pressure_too_high)

def test_get_altitude_at_pressure_negative_pressure_raises_value_error():
    """Tests that a negative pressure value raises a ValueError."""
    pressure_negative = -80_000.0
    with pytest.raises(ValueError, match="Atmospheric Pressure can not be negative !"):
        get_altitude_at_pressure(pressure_negative)