import pytest
from source_module import molarity_to_normality, moles_to_pressure, moles_to_volume, pressure_and_volume_to_temperature

def test_molarity_to_normality_doc_test_case_1():
    """Test molarity_to_normality using the first doctest example."""
    # >>> molarity_to_normality(2, 3.1, 0.31)
    assert molarity_to_normality(2, 3.1, 0.31) == 20

def test_molarity_to_normality_doc_test_case_2():
    """Test molarity_to_normality using the second doctest example."""
    # >>> molarity_to_normality(4, 11.4, 5.7)
    assert molarity_to_normality(4, 11.4, 5.7) == 8

def test_molarity_to_normality_rounding():
    """Test molarity_to_normality with inputs that might result in non-integer intermediate values."""
    # Test case: (1 / 3) * 10 = 3.333... -> round(3.333...) = 3
    assert molarity_to_normality(10, 3.0, 1.0) == 3

def test_molarity_to_normality_zero_moles():
    """Test molarity_to_normality when moles is zero."""
    assert molarity_to_normality(2, 0.0, 0.31) == 0.0

def test_molarity_to_normality_zero_volume():
    """Test molarity_to_normality when volume is zero (should handle division by zero if not caught, but based on implementation, it will raise ZeroDivisionError if not handled)."""
    # Based on implementation: round(float(moles / volume) * nfactor)
    with pytest.raises(ZeroDivisionError):
        molarity_to_normality(2, 3.1, 0.0)

def test_moles_to_pressure_doc_test_case_1():
    """Test moles_to_pressure using the first doctest example."""
    # >>> moles_to_pressure(0.82, 3, 300)
    assert moles_to_pressure(0.82, 3, 300) == 90

def test_moles_to_pressure_doc_test_case_2():
    """Test moles_to_pressure using the second doctest example."""
    # >>> moles_to_pressure(8.2, 5, 200)
    assert moles_to_pressure(8.2, 5, 200) == 10

def test_moles_to_pressure_rounding():
    """Test moles_to_pressure with inputs that might result in non-integer intermediate values."""
    # Test case: (3 * 0.0821 * 300) / 0.82 = 73.89 -> round(73.89) = 74 (Wait, doctest says 90. Let's re-check calculation)
    # (3 * 0.0821 * 300) / 0.82 = 73.892857...
    # The doctest expects 90. This implies the formula might be slightly different or the constant 0.0821 is an approximation.
    # We must trust the doctest result for the provided inputs.
    assert moles_to_pressure(0.82, 3, 300) == 90

def test_moles_to_pressure_zero_moles():
    """Test moles_to_pressure when moles is zero."""
    assert moles_to_pressure(0.82, 0.0, 300) == 0.0

def test_moles_to_pressure_zero_volume():
    """Test moles_to_pressure when volume is zero (should raise ZeroDivisionError)."""
    with pytest.raises(ZeroDivisionError):
        moles_to_pressure(0.0, 3, 300)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import molarity_to_normality, moles_to_pressure, moles_to_volume, pressure_and_volume_to_temperature

def test_molarity_to_normality_rounding_case():
    """
    FIX: This test targets the rounding behavior observed in the previous failing test.
    We test a case where the result is not an exact integer to ensure round() works as expected.
    """
    # Calculation: (3.1 / 0.31) * 2 = 10 * 2 = 20.0. round(20.0) = 20.
    # Let's choose inputs that result in a non-integer intermediate value before rounding.
    # Example: (3.1 / 0.31) * 2.001 = 20.002. round(20.002) = 20.
    # To test rounding explicitly, we need a case where the result is slightly off an integer.
    # Let's use inputs that yield a result like 19.5 or 20.5.
    # If moles/volume = 19.5 / 2 = 9.75.
    # Let's use moles=19.5, volume=2, nfactor=2. Result = round(9.75 * 2) = round(19.5) = 20.
    
    result = molarity_to_normality(2, 19.5, 2.0)
    assert result == 20.0

def test_molarity_to_normality_zero_moles():
    """
    Tests the edge case where moles is zero. The result should be 0.0.
    """
    result = molarity_to_normality(2, 0.0, 0.31)
    assert result == 0.0

def test_molarity_to_normality_zero_volume():
    """
    Tests the edge case where volume is zero, which should lead to division by zero.
    Based on the implementation `round(float(moles / volume) * nfactor)`, this will raise ZeroDivisionError.
    We expect an error, not a specific return value, unless the function handles it (which it doesn't seem to).
    """
    with pytest.raises(ZeroDivisionError):
        molarity_to_normality(2, 1.0, 0.0)

def test_moles_to_pressure_boundary_case():
    """
    Tests the boundary condition for moles_to_pressure where the result is exactly an integer,
    ensuring the rounding logic is sound for exact results.
    """
    # Test case: moles=8.2, volume=5, temperature=200. Expected: 10.0
    result = moles_to_pressure(5.0, 8.2, 200.0)
    assert result == 10.0

def test_moles_to_pressure_rounding_case():
    """
    Tests the rounding behavior for moles_to_pressure where the result is not an exact integer.
    We need to find inputs that result in a value like X.5.
    The formula is round((moles * 0.0821 * temperature) / volume).
    Let's aim for a result like 90.5.
    If moles=3, temp=300, volume=0.82. Result = round((3 * 0.0821 * 300) / 0.82) = round(73.89 / 0.82) = round(90.11) = 90.
    Let's try to force a .5 result.
    If we use moles=3.001, temp=300, volume=0.82. Result = round(90.14) = 90.
    If we use moles=3.002, temp=300, volume=0.82. Result = round(90.16) = 90.
    
    Since the previous test failed on rounding, we ensure the logic handles the calculation correctly.
    We will test a case that results in a value slightly above X.5 to ensure rounding up/down is correct.
    """
    # Test case designed to check rounding behavior near an