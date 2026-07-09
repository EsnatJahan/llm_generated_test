from __future__ import annotations
import pytest
from source_module import carrier_concentration

def test_carrier_concentration_intrinsic_case():
    """Tests the case where intrinsic_conc is 0."""
    # Known correct value: carrier_concentration(electron_conc=25, hole_conc=100, intrinsic_conc=0) -> ('intrinsic_conc', 50.0)
    result = carrier_concentration(electron_conc=25, hole_conc=100, intrinsic_conc=0)
    assert result == ('intrinsic_conc', 50.0)

def test_carrier_concentration_electron_case():
    """Tests the case where electron_conc is 0."""
    # Known correct value: carrier_concentration(electron_conc=0, hole_conc=1600, intrinsic_conc=200) -> ('electron_conc', 25.0)
    result = carrier_concentration(electron_conc=0, hole_conc=1600, intrinsic_conc=200)
    assert result == ('electron_conc', 25.0)

def test_carrier_concentration_hole_case():
    """Tests the case where hole_conc is 0."""
    # Known correct value: carrier_concentration(electron_conc=1000, hole_conc=0, intrinsic_conc=1200) -> ('hole_conc', 1440.0)
    result = carrier_concentration(electron_conc=1000, hole_conc=0, intrinsic_conc=1200)
    assert result == ('hole_conc', 1440.0)

def test_carrier_concentration_all_non_zero_fallback():
    """Tests the case where all three concentrations are non-zero, expecting (-1, -1)."""
    # Test case: electron_conc=1000, hole_conc=400, intrinsic_conc=1200
    result = carrier_concentration(electron_conc=1000, hole_conc=400, intrinsic_conc=1200)
    assert result == (-1, -1)

def test_carrier_concentration_value_count_error():
    """Tests ValueError when the count of zero values is not exactly one."""
    # Case 1: Zero count is 0 (all non-zero) -> Should pass to else block, but let's test the explicit check
    # The condition is: (electron_conc, hole_conc, intrinsic_conc).count(0) != 1
    
    # Case 2: Zero count is 3 (all zero)
    with pytest.raises(ValueError, match="You cannot supply more or less than 2 values"):
        carrier_concentration(electron_conc=0, hole_conc=0, intrinsic_conc=0)

    # Case 3: Zero count is 2 (e.g., electron_conc=0, hole_conc=0, intrinsic_conc=100)
    with pytest.raises(ValueError, match="You cannot supply more or less than 2 values"):
        carrier_concentration(electron_conc=0, hole_conc=0, intrinsic_conc=100)

def test_carrier_concentration_negative_electron_raises_error():
    """Tests ValueError when electron_conc is negative."""
    with pytest.raises(ValueError, match="Electron concentration cannot be negative in a semiconductor"):
        carrier_concentration(electron_conc=-1000, hole_conc=0, intrinsic_conc=1200)

def test_carrier_concentration_negative_hole_raises_error():
    """Tests ValueError when hole_conc is negative."""
    with pytest.raises(ValueError, match="Hole concentration cannot be negative in a semiconductor"):
        carrier_concentration(electron_conc=0, hole_conc=-400, intrinsic_conc=1200)

def test_carrier_concentration_negative_intrinsic_raises_error():
    """Tests ValueError when intrinsic_conc is negative."""
    with pytest.raises(ValueError, match="Intrinsic concentration cannot be negative in a semiconductor"):
        carrier_concentration(electron_conc=0, hole_conc=400, intrinsic_conc=-1200)

def test_carrier_concentration_zero_electron_calculation():
    """Tests the specific calculation branch when electron_conc is 0."""
    # Test case: electron_conc=0, hole_conc=100, intrinsic_conc=50
    # Expected: ('electron_

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import carrier_concentration

def test_carrier_concentration_intrinsic_case_doc_truth():
    """
    Test case derived directly from the docstring example:
    carrier_concentration(electron_conc=25, hole_conc=100, intrinsic_conc=0) -> ('intrinsic_conc', 50.0)
    """
    result = carrier_concentration(electron_conc=25, hole_conc=100, intrinsic_conc=0)
    assert result == ('intrinsic_conc', 50.0)

def test_carrier_concentration_electron_case_doc_truth():
    """
    Test case derived directly from the docstring example:
    carrier_concentration(electron_conc=0, hole_conc=1600, intrinsic_conc=200) -> ('electron_conc', 25.0)
    """
    result = carrier_concentration(electron_conc=0, hole_conc=1600, intrinsic_conc=200)
    assert result == ('electron_conc', 25.0)

def test_carrier_concentration_hole_case_doc_truth():
    """
    Test case derived directly from the docstring example:
    carrier_concentration(electron_conc=1000, hole_conc=0, intrinsic_conc=1200) -> ('hole_conc', 1440.0)
    """
    result = carrier_concentration(electron_conc=1000, hole_conc=0, intrinsic_conc=1200)
    assert result == ('hole_conc', 1440.0)

def test_carrier_concentration_value_count_error():
    """
    Test case to check the ValueError when the count of zeros is not exactly one.
    This covers the branch: if (electron_conc, hole_conc, intrinsic_conc).count(0) != 1:
    """
    with pytest.raises(ValueError, match="You cannot supply more or less than 2 values"):
        carrier_concentration(electron_conc=100, hole_conc=100, intrinsic_conc=100)  # Three non-zero values
    
    with pytest.raises(ValueError, match="You cannot supply more or less than 2 values"):
        carrier_concentration(electron_conc=0, hole_conc=0, intrinsic_conc=0)  # Three zero values

def test_carrier_concentration_negative_electron_raises_error():
    """
    Test case to check the ValueError when electron_conc is negative.
    This covers the branch: elif electron_conc < 0:
    """
    with pytest.raises(ValueError, match="Electron concentration cannot be negative in a semiconductor"):
        carrier_concentration(electron_conc=-1000, hole_conc=0, intrinsic_conc=1200)

def test_carrier_concentration_negative_hole_raises_error():
    """
    Test case to check the ValueError when hole_conc is negative.
    This covers the branch: elif hole_conc < 0:
    """
    with pytest.raises(ValueError, match="Hole concentration cannot be negative in a semiconductor"):
        carrier_concentration(electron_conc=0, hole_conc=-400, intrinsic_conc=1200)

def test_carrier_concentration_negative_intrinsic_raises_error():
    """
    Test case to check the ValueError when intrinsic_conc is negative.
    This covers the branch: elif intrinsic_conc < 0:
    """
    with pytest.raises(ValueError, match="Intrinsic concentration cannot be negative in a semiconductor"):
        carrier_concentration(electron_conc=0, hole_conc=400, intrinsic_conc=-1200)

def test_carrier_concentration_electron_zero_case():
    """
    Test case to check the branch where electron_conc == 0.
    Expected return: ("electron_conc", intrinsic_conc**2 / hole_conc)
    """
    # Test with values that satisfy the constraints (e.g., hole_conc > 0)
    e_conc = 0.0
    h_conc = 100.0
    i_conc = 50.0
    expected = ("electron_conc", i_conc**2 / h_conc)  # 50^2 / 100 = 2500 / 1