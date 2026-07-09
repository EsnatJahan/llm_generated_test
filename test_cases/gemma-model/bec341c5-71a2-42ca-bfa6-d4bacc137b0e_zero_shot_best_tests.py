import pytest
from math import exp
from source_module import charging_capacitor

def test_charging_capacitor_example_1():
    """Test case based on the first doctest example."""
    # charging_capacitor(source_voltage=.2,resistance=.9,capacitance=8.4,time_sec=.5) == 0.013
    result = charging_capacitor(source_voltage=0.2, resistance=0.9, capacitance=8.4, time_sec=0.5)
    assert result == 0.013

def test_charging_capacitor_example_2():
    """Test case based on the second doctest example."""
    # charging_capacitor(source_voltage=2.2,resistance=3.5,capacitance=2.4,time_sec=9) == 1.446
    result = charging_capacitor(source_voltage=2.2, resistance=3.5, capacitance=2.4, time_sec=9)
    assert result == 1.446

def test_charging_capacitor_example_3():
    """Test case based on the third doctest example."""
    # charging_capacitor(source_voltage=15,resistance=200,capacitance=20,time_sec=2) == 0.007
    result = charging_capacitor(source_voltage=15, resistance=200, capacitance=20, time_sec=2)
    assert result == 0.007

def test_charging_capacitor_example_4_scientific_notation():
    """Test case based on the fourth doctest example involving scientific notation for capacitance."""
    # charging_capacitor(20, 2000, 30*pow(10,-5), 4) == 19.975
    capacitance_value = 30 * (10**-5)
    result = charging_capacitor(source_voltage=20, resistance=2000, capacitance=capacitance_value, time_sec=4)
    assert result == 19.975

def test_charging_capacitor_zero_source_voltage_raises_value_error():
    """Test that a ValueError is raised when source_voltage is zero."""
    with pytest.raises(ValueError, match="Source voltage must be positive."):
        charging_capacitor(source_voltage=0, resistance=10.0, capacitance=0.30, time_sec=3)

def test_charging_capacitor_zero_source_voltage_negative_raises_value_error():
    """Test that a ValueError is raised when source_voltage is negative."""
    with pytest.raises(ValueError, match="Source voltage must be positive."):
        charging_capacitor(source_voltage=-5.0, resistance=10.0, capacitance=0.30, time_sec=3)

def test_charging_capacitor_zero_resistance_raises_value_error():
    """Test that a ValueError is raised when resistance is zero."""
    with pytest.raises(ValueError, match="Resistance must be positive."):
        charging_capacitor(source_voltage=10.0, resistance=0, capacitance=0.30, time_sec=3)

def test_charging_capacitor_negative_resistance_raises_value_error():
    """Test that a ValueError is raised when resistance is negative."""
    with pytest.raises(ValueError, match="Resistance must be positive."):
        charging_capacitor(source_voltage=10.0, resistance=-2000, capacitance=0.30, time_sec=3)

def test_charging_capacitor_zero_capacitance_raises_value_error():
    """Test that a ValueError is raised when capacitance is zero."""
    with pytest.raises(ValueError, match="Capacitance must be positive."):
        charging_capacitor(source_voltage=10.0, resistance=10.0, capacitance=0, time_sec=3)

def test_charging_capacitor_negative_capacitance_raises_value_error():
    """Test that a ValueError is raised when capacitance is negative."""
    with pytest.raises(ValueError, match="Capacitance must be positive."):
        charging_capacitor(source_voltage=10.0, resistance=10.0, capacitance=-0.30, time_sec=3)