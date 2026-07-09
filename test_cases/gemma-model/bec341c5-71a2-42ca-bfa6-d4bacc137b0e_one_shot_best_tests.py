import pytest
from math import exp
from source_module import charging_capacitor

def test_charging_capacitor_known_values_1():
    """Test charging_capacitor with the first known example values."""
    # charging_capacitor(source_voltage=.2,resistance=.9,capacitance=8.4,time_sec=.5) -> 0.013
    result = charging_capacitor(source_voltage=0.2, resistance=0.9, capacitance=8.4, time_sec=0.5)
    assert result == 0.013

def test_charging_capacitor_known_values_2():
    """Test charging_capacitor with the second known example values."""
    # charging_capacitor(source_voltage=2.2,resistance=3.5,capacitance=2.4,time_sec=9) -> 1.446
    result = charging_capacitor(source_voltage=2.2, resistance=3.5, capacitance=2.4, time_sec=9)
    assert result == 1.446

def test_charging_capacitor_known_values_3():
    """Test charging_capacitor with the third known example values."""
    # charging_capacitor(source_voltage=15,resistance=200,capacitance=20,time_sec=2) -> 0.007
    result = charging_capacitor(source_voltage=15, resistance=200, capacitance=20, time_sec=2)
    assert result == 0.007

def test_charging_capacitor_known_values_4_with_scientific_notation():
    """Test charging_capacitor with values involving scientific notation."""
    # charging_capacitor(20, 2000, 30*pow(10,-5), 4) -> 19.975
    capacitance_val = 30 * (10**-5)
    result = charging_capacitor(source_voltage=20, resistance=2000, capacitance=capacitance_val, time_sec=4)
    assert result == 19.975

def test_charging_capacitor_zero_source_voltage_raises_value_error():
    """Test that charging_capacitor raises ValueError when source_voltage is zero."""
    with pytest.raises(ValueError, match="Source voltage must be positive."):
        charging_capacitor(source_voltage=0, resistance=10.0, capacitance=0.30, time_sec=3)

def test_charging_capacitor_negative_source_voltage_raises_value_error():
    """Test that charging_capacitor raises ValueError when source_voltage is negative."""
    with pytest.raises(ValueError, match="Source voltage must be positive."):
        charging_capacitor(source_voltage=-5.0, resistance=10.0, capacitance=0.30, time_sec=3)

def test_charging_capacitor_zero_resistance_raises_value_error():
    """Test that charging_capacitor raises ValueError when resistance is zero."""
    with pytest.raises(ValueError, match="Resistance must be positive."):
        charging_capacitor(source_voltage=10.0, resistance=0, capacitance=0.30, time_sec=3)

def test_charging_capacitor_negative_resistance_raises_value_error():
    """Test that charging_capacitor raises ValueError when resistance is negative."""
    with pytest.raises(ValueError, match="Resistance must be positive."):
        charging_capacitor(source_voltage=10.0, resistance=-2000, capacitance=30, time_sec=4)

def test_charging_capacitor_zero_capacitance_raises_value_error():
    """Test that charging_capacitor raises ValueError when capacitance is zero."""
    with pytest.raises(ValueError, match="Capacitance must be positive."):
        charging_capacitor(source_voltage=30, resistance=1500, capacitance=0, time_sec=4)

def test_charging_capacitor_positive_inputs_result_is_between_0_and_source_voltage():
    """Test a standard case to ensure the result is physically plausible (between 0 and source_voltage)."""
    # Using inputs that should yield a result between 0 and source_voltage
    result = charging_capacitor(source_voltage=10.0, resistance=1.0, capacitance=1.0, time_sec=1.0)
    assert 0