from math import log
import pytest
from source_module import builtin_voltage
from scipy.constants import Boltzmann, physical_constants

# Define the known correct value for comparison
KNOWN_VALUE = 0.833370010652644

def test_builtin_voltage_normal_case():
    """
    Tests the builtin_voltage function with inputs that should yield the known correct result.
    """
    donor_conc = 1e17
    acceptor_conc = 1e17
    intrinsic_conc = 1e10
    result = builtin_voltage(donor_conc, acceptor_conc, intrinsic_conc)
    assert result == KNOWN_VALUE

def test_builtin_voltage_boundary_case_donor_equals_intrinsic():
    """
    Tests the case where donor concentration is equal to intrinsic concentration,
    which should raise a ValueError.
    """
    with pytest.raises(ValueError) as excinfo:
        builtin_voltage(donor_conc=1000, acceptor_conc=1000, intrinsic_conc=1000)
    assert "Donor concentration should be greater than intrinsic concentration" in str(excinfo.value)

def test_builtin_voltage_boundary_case_acceptor_equals_intrinsic():
    """
    Tests the case where acceptor concentration is equal to intrinsic concentration,
    which should raise a ValueError.
    """
    with pytest.raises(ValueError) as excinfo:
        builtin_voltage(donor_conc=1000, acceptor_conc=1000, intrinsic_conc=1000)
    # The logic checks donor first, so if donor > intrinsic is false (donor <= intrinsic),
    # it checks acceptor. Since donor=intrinsic, the first check fails, and it proceeds to check acceptor.
    # However, based on the code structure:
    # 1. donor_conc <= 0 (False)
    # 2. acceptor_conc <= 0 (False)
    # 3. intrinsic_conc <= 0 (False)
    # 4. donor_conc <= intrinsic_conc (True, 1000 <= 1000) -> Raises error about donor
    # Let's test the specific failure path documented:
    # builtin_voltage(donor_conc=1000, acceptor_conc=1000, intrinsic_conc=0) -> ValueError: Intrinsic concentration should be positive (Tested below)
    
    # Re-evaluating based on the provided docstring examples:
    # builtin_voltage(donor_conc=1000, acceptor_conc=1000, intrinsic_conc=0) -> ValueError: Intrinsic concentration should be positive
    
    # Testing the case where acceptor_conc <= intrinsic_conc is triggered (assuming intrinsic_conc > 0)
    with pytest.raises(ValueError) as excinfo:
        builtin_voltage(donor_conc=1000, acceptor_conc=1000, intrinsic_conc=2000)
    assert "Acceptor concentration should be greater than intrinsic concentration" in str(excinfo.value)


def test_builtin_voltage_boundary_case_donor_less_than_intrinsic():
    """
    Tests the case where donor concentration is less than intrinsic concentration,
    which should raise a ValueError.
    """
    with pytest.raises(ValueError) as excinfo:
        builtin_voltage(donor_conc=1000, acceptor_conc=1000, intrinsic_conc=2000)
    assert "Donor concentration should be greater than intrinsic concentration" in str(excinfo.value)

def test_builtin_voltage_boundary_case_acceptor_less_than_intrinsic():
    """
    Tests the case where acceptor concentration is less than intrinsic concentration,
    which should raise a ValueError.
    """
    with pytest.raises(ValueError) as excinfo:
        builtin_voltage(donor_conc=1000, acceptor_conc=1000, intrinsic_conc=2000)
    assert "Acceptor concentration should be greater than intrinsic concentration" in str(excinfo.value)


def test_builtin_voltage_error_case_donor_zero():
    """
    Tests that a ValueError is raised when donor concentration is zero.
    """
    with pytest.raises(ValueError) as excinfo:
        builtin_voltage(donor_conc=0, acceptor_conc=1600, intrinsic_conc=200)

# --- New tests from Iteration 2 ---
from math import log
import pytest
from unittest.mock import patch
from source_module import builtin_voltage

# FIX: Test the documented normal case to ensure the calculation is correct.
def test_builtin_voltage_normal_case():
    """Tests the documented example case for builtin_voltage."""
    expected_value = 0.833370010652644
    result = builtin_voltage(donor_conc=1e17, acceptor_conc=1e17, intrinsic_conc=1e10)
    assert result == expected_value

# FIX: Test the branch where acceptor_conc <= intrinsic_conc, which previously failed.
def test_builtin_voltage_acceptor_less_than_intrinsic():
    """Tests the ValueError raised when acceptor concentration is not greater than intrinsic concentration."""
    # Inputs: donor_conc=1000, acceptor_conc=1000, intrinsic_conc=1000 (Acceptor <= Intrinsic)
    with pytest.raises(ValueError, match="Acceptor concentration should be greater than intrinsic concentration"):
        builtin_voltage(donor_conc=1000, acceptor_conc=1000, intrinsic_conc=1000)
    
    # Test a case where acceptor is strictly less than intrinsic
    with pytest.raises(ValueError, match="Acceptor concentration should be greater than intrinsic concentration"):
        builtin_voltage(donor_conc=1000, acceptor_conc=3000, intrinsic_conc=4000)

# FIX: Test the branch where donor_conc <= intrinsic_conc, which previously passed but needs explicit coverage verification.
def test_builtin_voltage_donor_less_than_or_equal_to_intrinsic():
    """Tests the ValueError raised when donor concentration is not greater than intrinsic concentration."""
    # Test case: donor_conc == intrinsic_conc (should fail)
    with pytest.raises(ValueError, match="Donor concentration should be greater than intrinsic concentration"):
        builtin_voltage(donor_conc=1000, acceptor_conc=1000, intrinsic_conc=1000)
    
    # Test case: donor_conc < intrinsic_conc (should fail)
    with pytest.raises(ValueError, match="Donor concentration should be greater than intrinsic concentration"):
        builtin_voltage(donor_conc=1000, acceptor_conc=1000, intrinsic_conc=2000)

# FIX: Test the branch where intrinsic_conc <= 0, which previously failed.
def test_builtin_voltage_intrinsic_zero():
    """Tests the ValueError raised when intrinsic concentration is zero."""
    with pytest.raises(ValueError, match="Intrinsic concentration should be positive"):
        builtin_voltage(donor_conc=1000, acceptor_conc=1000, intrinsic_conc=0)

# FIX: Test the calculation branch (the 'else' block) to ensure it executes correctly.
def test_builtin_voltage_calculation_branch():
    """Tests the main calculation path when all concentration constraints are met."""
    # Inputs chosen to satisfy all constraints:
    # donor_conc > intrinsic_conc (e.g., 1e17 > 1e10)
    # acceptor_conc > intrinsic_conc (e.g., 1e17 > 1e10)
    donor_c = 1e17
    acceptor_c = 1e17
    intrinsic_c = 1e10
    
    # Expected calculation: Boltzmann * log((1e17 * 1e17) / (1e10**2)) / eV
    # log((1e34) / 1e20) = log(1e14) approx 32.236
    # Result should be approx Boltzmann * 32.236 / eV
    
    expected_value = (
        # Using the known result from the docstring for verification, 
        # as the exact constants might vary slightly depending on scipy version, 
        # but we rely on the documented value for the specific inputs.
        # We use the documented value for robustness.
        0.833370010652644 
    )
    
    result = builtin_voltage(donor_conc=donor_c, acceptor_conc=acceptor_c, intrinsic_conc=intrinsic_c)
    assert result == pytest.approx(expected_value)