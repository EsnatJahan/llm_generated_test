import pytest
from source_module import get_altitude_at_pressure

def test_get_altitude_at_pressure_standard_case_1() -> None:
    """
    Tests the altitude calculation for a pressure of 100,000 Pa,
    matching the documented example.
    """
    expected_altitude = 105.47836610778828
    actual_altitude = get_altitude_at_pressure(100_000)
    assert actual_altitude == pytest.approx(expected_altitude)

def test_get_altitude_at_pressure_sea_level_pressure() -> None:
    """
    Tests the altitude calculation when the pressure is exactly the sea level pressure (101325 Pa),
    which should result in 0.0 altitude.
    """
    expected_altitude = 0.0
    actual_altitude = get_altitude_at_pressure(101_325)
    assert actual_altitude == expected_altitude

def test_get_altitude_at_pressure_standard_case_2() -> None:
    """
    Tests the altitude calculation for a pressure of 80,000 Pa,
    matching the documented example.
    """
    expected_altitude = 1855.873388064995
    actual_altitude = get_altitude_at_pressure(80_000)
    assert actual_altitude == pytest.approx(expected_altitude)

def test_get_altitude_at_pressure_boundary_case_just_below_limit() -> None:
    """
    Tests a pressure slightly below the sea level pressure to ensure a positive altitude is calculated.
    """
    pressure = 101_324.9
    # Since the formula is continuous and the result should be very close to 0, we check if it's near 0.
    actual_altitude = get_altitude_at_pressure(pressure)
    assert actual_altitude > 0.0
    assert actual_altitude < 1e-9 # Should be very close to zero

def test_get_altitude_at_pressure_boundary_case_just_above_limit_raises_value_error() -> None:
    """
    Tests that a pressure strictly greater than the sea level pressure (101325 Pa) raises a ValueError.
    """
    with pytest.raises(ValueError) as excinfo:
        get_altitude_at_pressure(101_325.0001)
    assert "Value Higher than Pressure at Sea Level !" in str(excinfo.value)

def test_get_altitude_at_pressure_negative_pressure_raises_value_error() -> None:
    """
    Tests that a negative pressure input raises a ValueError, as atmospheric pressure cannot be negative.
    """
    with pytest.raises(ValueError) as excinfo:
        get_altitude_at_pressure(-80_000)
    assert "Atmospheric Pressure can not be negative !" in str(excinfo.value)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import get_altitude_at_pressure

def test_get_altitude_at_pressure_doc_example_1():
    """
    Test case based on the first doctest example: pressure=100_000.
    Expected result is 105.47836610778828.
    """
    expected = 105.47836610778828
    result = get_altitude_at_pressure(pressure=100_000)
    assert result == pytest.approx(expected)

def test_get_altitude_at_pressure_doc_example_2_sea_level():
    """
    Test case based on the second doctest example: pressure=101_325 (sea level pressure).
    Expected result is 0.0.
    """
    expected = 0.0
    result = get_altitude_at_pressure(pressure=101_325)
    assert result == pytest.approx(expected)

def test_get_altitude_at_pressure_doc_example_3():
    """
    Test case based on the third doctest example: pressure=80_000.
    Expected result is 1855.873388064995.
    """
    expected = 1855.873388064995
    result = get_altitude_at_pressure(pressure=80_000)
    assert result == pytest.approx(expected)

def test_get_altitude_at_pressure_boundary_just_below_limit():
    """
    Test case for the boundary condition just below the maximum allowed pressure (101325 Pa).
    This tests the calculation path without raising an error.
    """
    pressure = 101324.999
    # Calculate expected value using the formula: 44330 * (1 - (P/101325)**(1/5.5255))
    expected = 44330 * (1 - (101324.999 / 101325) ** (1 / 5.5255))
    result = get_altitude_at_pressure(pressure=pressure)
    assert result == pytest.approx(expected)

def test_get_altitude_at_pressure_boundary_just_above_limit_raises_value_error():
    """
    Test case for the boundary condition just above the maximum allowed pressure (101325 Pa).
    This should raise a ValueError as per the docstring.
    """
    pressure = 101325.001
    with pytest.raises(ValueError, match="Value Higher than Pressure at Sea Level !"):
        get_altitude_at_pressure(pressure=pressure)

def test_get_altitude_at_pressure_negative_pressure_raises_value_error():
    """
    Test case for the boundary condition of negative pressure.
    This should raise a ValueError as per the docstring.
    """
    pressure = -1.0
    with pytest.raises(ValueError, match="Atmospheric Pressure can not be negative !"):
        get_altitude_at_pressure(pressure=pressure)

def test_get_altitude_at_pressure_zero_pressure_raises_value_error():
    """
    Test case for zero pressure, which is negative and should raise an error.
    This ensures the negative check handles zero correctly (as it's < 0).
    """
    pressure = 0.0
    with pytest.raises(ValueError, match="Atmospheric Pressure can not be negative !"):
        get_altitude_at_pressure(pressure=pressure)

def test_get_altitude_at_pressure_very_low_positive_pressure():
    """
    Test case for a very low positive pressure (e.g., near vacuum, but positive).
    This tests the calculation path for small positive inputs.
    """
    pressure = 1.0
    # Calculate expected value using the formula
    expected = 44330 * (1 - (1.0 / 101325) ** (1 / 5.5255))
    result = get_altitude_at_pressure(pressure=pressure)
    assert result == pytest