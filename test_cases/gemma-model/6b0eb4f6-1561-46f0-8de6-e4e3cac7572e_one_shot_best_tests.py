from __future__ import annotations
import pytest
from source_module import electric_conductivity
import math

# Constants derived from the source code
ELECTRON_CHARGE = 1.6021e-19  # units = C

def test_electric_conductivity_case_mobility_is_zero():
    """
    Tests the case where mobility is zero, expecting the result to be Electron Mobility.
    Based on doctest: electric_conductivity(conductivity=25, electron_conc=100, mobility=0)
    """
    expected = ('mobility', 1.5604519068722301e+18)
    result = electric_conductivity(conductivity=25, electron_conc=100, mobility=0)
    assert result == expected

def test_electric_conductivity_case_conductivity_is_zero():
    """
    Tests the case where conductivity is zero, expecting the result to be Conductivity.
    Based on doctest: electric_conductivity(conductivity=0, electron_conc=1600, mobility=200)
    """
    expected = ('conductivity', 5.12672e-14)
    result = electric_conductivity(conductivity=0, electron_conc=1600, mobility=200)
    assert result == expected

def test_electric_conductivity_case_electron_conc_is_zero():
    """
    Tests the case where electron concentration is zero, expecting the result to be Electron Concentration.
    Based on doctest: electric_conductivity(conductivity=1000, electron_conc=0, mobility=1200)
    """
    expected = ('electron_conc', 5.201506356240767e+18)
    result = electric_conductivity(conductivity=1000, electron_conc=0, mobility=1200)
    assert result == expected

def test_electric_conductivity_negative_conductivity_raises_value_error():
    """
    Tests that a negative conductivity input raises a ValueError.
    Based on doctest: electric_conductivity(conductivity=-10, electron_conc=100, mobility=0)
    """
    with pytest.raises(ValueError, match="Conductivity cannot be negative"):
        electric_conductivity(conductivity=-10, electron_conc=100, mobility=0)

def test_electric_conductivity_negative_electron_conc_raises_value_error():
    """
    Tests that a negative electron concentration input raises a ValueError.
    Based on doctest: electric_conductivity(conductivity=50, electron_conc=-10, mobility=0)
    """
    with pytest.raises(ValueError, match="Electron concentration cannot be negative"):
        electric_conductivity(conductivity=50, electron_conc=-10, mobility=0)

def test_electric_conductivity_negative_mobility_raises_value_error():
    """
    Tests that a negative mobility input raises a ValueError.
    Based on doctest: electric_conductivity(conductivity=50, electron_conc=0, mobility=-10)
    """
    with pytest.raises(ValueError, match="mobility cannot be negative"):
        electric_conductivity(conductivity=50, electron_conc=0, mobility=-10)

def test_electric_conductivity_all_inputs_zero_raises_value_error():
    """
    Tests the case where all inputs are zero, which should trigger the "more or less than 2 values" error.
    Based on doctest: electric_conductivity(conductivity=50, electron_conc=0, mobility=0)
    """
    with pytest.raises(ValueError, match="You cannot supply more or less than 2 values"):
        electric_conductivity(conductivity=50, electron_conc=0, mobility=0)

def test_electric_conductivity_too_many_inputs_raises_value_error():
    """
    Tests the case where three non-zero inputs are provided, which should trigger the "more or less than 2 values" error.
    Based on doctest: electric_conductivity(conductivity=50, electron_conc=200, mobility=300)
    """
    with pytest.raises(ValueError, match="You cannot supply more or less than 2 values"):
        electric_conductivity(conductivity=50, electron_conc=200, mobility=300)