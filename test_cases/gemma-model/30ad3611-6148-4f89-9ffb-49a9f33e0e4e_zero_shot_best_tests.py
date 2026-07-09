from __future__ import annotations
import pytest
from source_module import carrier_concentration

def test_carrier_concentration_intrinsic_case_from_doctest():
    """
    Tests the case where intrinsic_conc is 0, expecting the intrinsic concentration calculation.
    Based on doctest: carrier_concentration(electron_conc=25, hole_conc=100, intrinsic_conc=0) -> ('intrinsic_conc', 50.0)
    """
    result = carrier_concentration(electron_conc=25, hole_conc=100, intrinsic_conc=0)
    assert result == ('intrinsic_conc', 50.0)

def test_carrier_concentration_electron_case_from_doctest():
    """
    Tests the case where electron_conc is 0, expecting the electron concentration calculation.
    Based on doctest: carrier_concentration(electron_conc=0, hole_conc=1600, intrinsic_conc=200) -> ('electron_conc', 25.0)
    """
    result = carrier_concentration(electron_conc=0, hole_conc=1600, intrinsic_conc=200)
    assert result == ('electron_conc', 25.0)

def test_carrier_concentration_hole_case_from_doctest():
    """
    Tests the case where hole_conc is 0, expecting the hole concentration calculation.
    Based on doctest: carrier_concentration(electron_conc=1000, hole_conc=0, intrinsic_conc=1200) -> ('hole_conc', 1440.0)
    """
    result = carrier_concentration(electron_conc=1000, hole_conc=0, intrinsic_conc=1200)
    assert result == ('hole_conc', 1440.0)

def test_carrier_concentration_multiple_zeros_raises_value_error():
    """
    Tests the case where more than one concentration is zero, expecting a ValueError.
    Based on doctest: carrier_concentration(electron_conc=1000, hole_conc=400, intrinsic_conc=1200) raises ValueError.
    """
    with pytest.raises(ValueError, match="You cannot supply more or less than 2 values"):
        carrier_concentration(electron_conc=1000, hole_conc=400, intrinsic_conc=1200)

def test_carrier_concentration_negative_electron_raises_value_error():
    """
    Tests that a negative electron concentration raises a ValueError.
    Based on doctest: carrier_concentration(electron_conc=-1000, hole_conc=0, intrinsic_conc=1200) raises ValueError.
    """
    with pytest.raises(ValueError, match="Electron concentration cannot be negative in a semiconductor"):
        carrier_concentration(electron_conc=-1000, hole_conc=0, intrinsic_conc=1200)

def test_carrier_concentration_negative_hole_raises_value_error():
    """
    Tests that a negative hole concentration raises a ValueError.
    Based on doctest: carrier_concentration(electron_conc=0, hole_conc=-400, intrinsic_conc=1200) raises ValueError.
    """
    with pytest.raises(ValueError, match="Hole concentration cannot be negative in a semiconductor"):
        carrier_concentration(electron_conc=0, hole_conc=-400, intrinsic_conc=1200)

def test_carrier_concentration_negative_intrinsic_raises_value_error():
    """
    Tests that a negative intrinsic concentration raises a ValueError.
    Based on doctest: carrier_concentration(electron_conc=0, hole_conc=400, intrinsic_conc=-1200) raises ValueError.
    """
    with pytest.raises(ValueError, match="Intrinsic concentration cannot be negative in a semiconductor"):
        carrier_concentration(electron_conc=0, hole_conc=400, intrinsic_conc=-1200)

def test_carrier_concentration_all_positive_and_non_zero_returns_error():
    """
    Tests the final 'else' branch where all inputs are non-zero and positive, expecting (-1, -1).
    """
    result = carrier_concentration(electron_conc=100, hole_conc=100, intrinsic_conc=100)