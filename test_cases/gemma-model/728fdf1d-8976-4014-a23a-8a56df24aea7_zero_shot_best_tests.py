import pytest
from source_module import convert_time

def test_convert_time_seconds_to_hours_exact_match():
    """Tests conversion from seconds to hours, matching a known exact value."""
    # Known correct value: convert_time(3600, "seconds", "hours") -> 1.0
    result = convert_time(3600, "seconds", "hours")
    assert result == 1.0

def test_convert_time_case_insensitivity_and_rounding():
    """Tests conversion with mixed case units and checks for rounding to 3 decimal places."""
    # Known correct value: convert_time(3500, "Seconds", "Hours") -> 0.972
    result = convert_time(3500, "Seconds", "Hours")
    assert result == 0.972

def test_convert_time_days_to_hours_from_string_input():
    """Tests conversion involving a unit name that requires lowercasing and checks a known value."""
    # Known correct value: convert_time(1, "DaYs", "hours") -> 24.0
    result = convert_time(1, "DaYs", "hours")
    assert result == 24.0

def test_convert_time_minutes_to_seconds_large_conversion():
    """Tests conversion from minutes to seconds, checking a large resulting value."""
    # Known correct value: convert_time(120, "minutes", "SeCoNdS") -> 7200.0
    result = convert_time(120, "minutes", "SeCoNdS")
    assert result == 7200.0

def test_convert_time_weeks_to_days_conversion():
    """Tests conversion from weeks to days, checking a known value."""
    # Known correct value: convert_time(2, "WEEKS", "days") -> 14.0
    result = convert_time(2, "WEEKS", "days")
    assert result == 14.0

def test_convert_time_hours_to_minutes_fractional_input():
    """Tests conversion involving a fractional input and checks the result."""
    # Known correct value: convert_time(0.5, "hours", "MINUTES") -> 30.0
    result = convert_time(0.5, "hours", "MINUTES")
    assert result == 30.0

def test_convert_time_negative_time_value_raises_value_error():
    """Tests that a negative time_value raises a ValueError."""
    with pytest.raises(ValueError, match="'time_value' must be a non-negative number."):
        convert_time(-3600, "seconds", "hours")

def test_convert_time_non_numeric_time_value_raises_value_error():
    """Tests that a non-numeric time_value (string) raises a ValueError."""
    with pytest.raises(ValueError, match="'time_value' must be a non-negative number."):
        convert_time("Hello", "hours", "minutes")

def test_convert_time_list_time_value_raises_value_error():
    """Tests that a list input for time_value raises a ValueError."""
    with pytest.raises(ValueError, match="'time_value' must be a non-negative number."):
        convert_time([0, 1, 2], "weeks", "days")

def test_convert_time_invalid_unit_from_raises_value_error():
    """Tests that an invalid unit_from raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        convert_time(1, "cool", "century")
    assert "Invalid unit cool is not in seconds, minutes, hours, days, weeks, months, years." in str(excinfo.value)

def test_convert_time_invalid_unit_to_raises_value_error():
    """Tests that an invalid unit_to raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        convert_time(1, "seconds", "hot")
    assert "Invalid unit hot is not in seconds, minutes, hours, days, weeks, months, years." in str(excinfo.value)