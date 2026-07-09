import pytest
from source_module import convert_time

def test_convert_time_known_values():
    """Tests conversion functions against known correct values from documentation."""
    # convert_time(3600, "seconds", "hours") -> 1.0
    assert convert_time(3600, "seconds", "hours") == 1.0
    # convert_time(3500, "Seconds", "Hours") -> 0.972
    assert convert_time(3500, "Seconds", "Hours") == 0.972
    # convert_time(1, "DaYs", "hours") -> 24.0
    assert convert_time(1, "DaYs", "hours") == 24.0
    # convert_time(120, "minutes", "SeCoNdS") -> 7200.0
    assert convert_time(120, "minutes", "SeCoNdS") == 7200.0
    # convert_time(2, "WEEKS", "days") -> 14.0
    assert convert_time(2, "WEEKS", "days") == 14.0
    # convert_time(0.5, "hours", "MINUTES") -> 30.0
    assert convert_time(0.5, "hours", "MINUTES") == 30.0

def test_convert_time_case_insensitivity():
    """Tests that unit names are handled case-insensitively."""
    # Test case insensitivity for unit_from
    assert convert_time(3600, "Seconds", "hours") == 1.0
    # Test case insensitivity for unit_to
    assert convert_time(120, "minutes", "seconds") == 7200.0

def test_convert_time_zero_value():
    """Tests conversion when the input time value is zero."""
    # If time_value is 0, the result should be 0, regardless of units.
    assert convert_time(0, "hours", "days") == 0.0

def test_convert_time_negative_value_raises_value_error():
    """Tests that a negative time_value raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        convert_time(-3600, "seconds", "hours")
    assert "'time_value' must be a non-negative number." in str(excinfo.value)

def test_convert_time_non_numeric_input_raises_value_error():
    """Tests that non-numeric time_value raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        convert_time("Hello", "hours", "minutes")
    assert "'time_value' must be a non-negative number." in str(excinfo.value)

def test_convert_time_list_input_raises_value_error():
    """Tests that list input for time_value raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        convert_time([0, 1, 2], "weeks", "days")
    assert "'time_value' must be a non-negative number." in str(excinfo.value)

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

def test_convert_time_both_units_invalid_raises_value_error():
    """Tests that if both units are invalid, an error is raised based on the first invalid unit encountered."""
    with pytest.raises(ValueError) as excinfo:
        convert_time(1, "invalid_from", "invalid_to")
    # Since 'invalid_from