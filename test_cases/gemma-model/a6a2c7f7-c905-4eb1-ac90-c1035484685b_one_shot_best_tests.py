import pytest
from source_module import (
    get_significant_digits,
    get_multiplier,
    get_tolerance,
    get_temperature_coeffecient,
    get_band_type_count,
    check_validity,
    calculate_resistance,
)

def test_get_significant_digits_valid_colors():
    """Tests get_significant_digits with valid color combinations."""
    assert get_significant_digits(['Black', 'Blue']) == '06'
    assert get_significant_digits(['Brown', 'Red']) == '12'
    assert get_significant_digits(['Yellow', 'Green', 'Black']) == '450'

def test_get_significant_digits_invalid_color():
    """Tests get_significant_digits raises ValueError for invalid colors."""
    with pytest.raises(ValueError, match="Aqua is not a valid color for significant figure bands"):
        get_significant_digits(['Aqua', 'Blue'])

def test_get_significant_digits_empty_list():
    """Tests get_significant_digits with an empty list."""
    assert get_significant_digits([]) == ''

def test_get_multiplier_valid_color():
    """Tests get_multiplier with a valid color."""
    assert get_multiplier('Gold') == 0.1
    assert get_multiplier('Red') == 100.0
    assert get_multiplier('Silver') == 0.01

def test_get_multiplier_invalid_color():
    """Tests get_multiplier raises ValueError for invalid colors."""
    with pytest.raises(ValueError, match="Ivory is not a valid color for multiplier band"):
        get_multiplier('Ivory')

def test_get_tolerance_valid_color():
    """Tests get_tolerance with a valid color."""
    assert get_tolerance('Green') == 0.5
    assert get_tolerance('Silver') == 10.0
    assert get_tolerance('Gold') == 5.0

def test_get_tolerance_invalid_color():
    """Tests get_tolerance raises ValueError for invalid colors."""
    with pytest.raises(ValueError, match="Indigo is not a valid color for tolerance band"):
        get_tolerance('Indigo')

def test_get_temperature_coeffecient_valid_color():
    """Tests get_temperature_coeffecient with a valid color."""
    assert get_temperature_coeffecient('Yellow') == 25
    assert get_temperature_coeffecient('Grey') == 1

def test_get_temperature_coeffecient_invalid_color():
    """Tests get_temperature_coeffecient raises ValueError for invalid colors."""
    with pytest.raises(ValueError, match="Cyan is not a valid color for temperature coeffecient band"):
        get_temperature_coeffecient('Cyan')

def test_get_band_type_count_valid_cases():
    """Tests get_band_type_count for valid band counts and types."""
    # 3 bands: significant should be 2
    assert get_band_type_count(3, 'significant') == 2
    # 4 bands: significant should be 2
    assert get_band_type_count(4, 'significant') == 2
    # 6 bands: temp_coeffecient should be 1
    assert get_band_type_count(6, 'temp_coeffecient') == 1

def test_get_band_type_count_invalid_number_of_bands():
    """Tests get_band_type_count raises ValueError for invalid total number of bands."""
    with pytest.raises(ValueError, match="2 is not a valid number of bands"):
        get_band_type_count(2, 'significant')
    with pytest.raises(ValueError, match="0 is not a valid number of bands"):
        get_band_type_count(0, 'significant')

def test_get_band_type_count_invalid_type():
    """Tests get_band_type_count raises ValueError for invalid band type for a given count."""
    with pytest.raises(ValueError, match="sign is not valid for a 3 band resistor"):
        get_band_type_count(3, 'sign')
    with pytest.raises(ValueError, match="tolerance is not valid for a 3 band resistor"):
        get_band_type_count(3, 'tolerance')