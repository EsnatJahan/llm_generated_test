from __future__ import annotations
import pytest
from source_module import *

def test_electric_conductivity_calculates_mobility():
    """
    Tests the case where conductivity is non-zero, electron_conc is non-zero, and mobility is zero.
    Expected result matches the first doctest example.
    """
    conductivity = 25.0
    electron_conc = 100.0
    mobility = 0.0
    expected_result = ('mobility', 1.5604519068722301e+18)
    
    result = electric_conductivity(conductivity=conductivity, electron_conc=electron_conc, mobility=mobility)
    assert result == expected_result

def test_electric_conductivity_calculates_conductivity():
    """
    Tests the case where conductivity is zero.
    Expected result matches the second doctest example.
    """
    conductivity = 0.0
    electron_conc = 1600.0
    mobility = 200.0
    expected_result = ('conductivity', 5.12672e-14)
    
    result = electric_conductivity(conductivity=conductivity, electron_conc=electron_conc, mobility=mobility)
    assert result == expected_result

def test_electric_conductivity_calculates_electron_concentration():
    """
    Tests the case where electron_conc is zero.
    Expected result matches the third doctest example.
    """
    conductivity = 1000.0
    electron_conc = 0.0
    mobility = 1200.0
    expected_result = ('electron_conc', 5.201506356240767e+18)
    
    result = electric_conductivity(conductivity=conductivity, electron_conc=electron_conc, mobility=mobility)
    assert result == expected_result

def test_electric_conductivity_raises_value_error_for_negative_conductivity():
    """
    Tests that a ValueError is raised when conductivity is negative.
    """
    with pytest.raises(ValueError, match="Conductivity cannot be negative"):
        electric_conductivity(conductivity=-10.0, electron_conc=100.0, mobility=0.0)

def test_electric_conductivity_raises_value_error_for_negative_electron_concentration():
    """
    Tests that a ValueError is raised when electron_conc is negative.
    """
    with pytest.raises(ValueError, match="Electron concentration cannot be negative"):
        electric_conductivity(conductivity=50.0, electron_conc=-10.0, mobility=0.0)

def test_electric_conductivity_raises_value_error_for_negative_mobility():
    """
    Tests that a ValueError is raised when mobility is negative.
    """
    with pytest.raises(ValueError, match="mobility cannot be negative"):
        electric_conductivity(conductivity=50.0, electron_conc=0.0, mobility=-10.0)

def test_electric_conductivity_raises_value_error_for_too_many_values():
    """
    Tests that a ValueError is raised when more than two inputs are zero.
    (Specifically, when all three are zero, or when two are zero and the third is non-zero, 
    the logic checks if exactly one is zero. This test focuses on the failure case described in doctests.)
    """
    # Case: conductivity=50, electron_conc=200, mobility=300 (3 non-zero values, fails the count check)
    with pytest.raises(ValueError, match="You cannot supply more or less than 2 values"):
        electric_conductivity(conductivity=50.0, electron_conc=200.0, mobility=300.0)

def test_electric_conductivity_raises_value_error_for_zero_mobility_and_zero_conductivity_and_conc():
    """
    Tests the boundary condition where all inputs are zero, which should trigger the 'too many/few values' error.
    (conductivity=50, electron_conc=0, mobility=0)
    """
    with pytest.raises(ValueError, match="You cannot supply more or less than 2 values"):
        electric_conductivity(conductivity=50.0, electron_conc=0.0, mobility=0.0)