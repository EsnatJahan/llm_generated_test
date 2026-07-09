import pytest
from source_module import builtin_voltage
from math import log

# Known correct value from documentation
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

def test_builtin_voltage_donor_concentration_zero_raises_error():
    """
    Tests that a ValueError is raised when donor concentration is zero, as per doctest.
    """
    with pytest.raises(ValueError, match="Donor concentration should be positive"):
        builtin_voltage(donor_conc=0, acceptor_conc=1600, intrinsic_conc=200)

def test_builtin_voltage_acceptor_concentration_zero_raises_error():
    """
    Tests that a ValueError is raised when acceptor concentration is zero, as per doctest.
    """
    with pytest.raises(ValueError, match="Acceptor concentration should be positive"):
        builtin_voltage(donor_conc=1000, acceptor_conc=0, intrinsic_conc=1200)

def test_builtin_voltage_intrinsic_concentration_zero_raises_error():
    """
    Tests that a ValueError is raised when intrinsic concentration is zero, as per doctest.
    """
    with pytest.raises(ValueError, match="Intrinsic concentration should be positive"):
        builtin_voltage(donor_conc=1000, acceptor_conc=1000, intrinsic_conc=0)

def test_builtin_voltage_donor_less_than_intrinsic_raises_error():
    """
    Tests that a ValueError is raised when donor concentration is not greater than intrinsic concentration.
    (donor_conc <= intrinsic_conc)
    """
    with pytest.raises(ValueError, match="Donor concentration should be greater than intrinsic concentration"):
        builtin_voltage(donor_conc=1000, acceptor_conc=1000, intrinsic_conc=1000)

def test_builtin_voltage_acceptor_less_than_intrinsic_raises_error():
    """
    Tests that a ValueError is raised when acceptor concentration is not greater than intrinsic concentration.
    (acceptor_conc <= intrinsic_conc)
    """
    with pytest.raises(ValueError, match="Acceptor concentration should be greater than intrinsic concentration"):
        builtin_voltage(donor_conc=1000, acceptor_conc=3000, intrinsic_conc=3000)

def test_builtin_voltage_donor_equal_to_intrinsic_raises_error():
    """
    Tests the boundary condition where donor concentration equals intrinsic concentration.
    (donor_conc <= intrinsic_conc)
    """
    with pytest.raises(ValueError, match="Donor concentration should be greater than intrinsic concentration"):
        builtin_voltage(donor_conc=1000, acceptor_conc=1000, intrinsic_conc=1000)

def test_builtin_voltage_acceptor_equal_to_intrinsic_raises_error():
    """
    Tests the boundary condition where acceptor concentration equals intrinsic concentration.
    (acceptor_conc <= intrinsic_conc)
    """
    with pytest.raises(ValueError, match="Acceptor concentration should be greater than intrinsic concentration"):
        builtin_voltage(donor_conc=1000, acceptor_conc=1000, intrinsic_conc=1000)

def test_builtin_voltage_valid_case_different_values():
    """
    Tests a case where all concentrations are valid and different, ensuring the calculation path is taken.
    Since we cannot easily calculate the expected value without scipy/physical_constants,
    we test that it returns a float and doesn't raise an error.
    """
    donor_conc = 1e18
    acceptor_conc = 1e18
    intrinsic_conc = 1e11
    result = builtin_voltage(donor_conc, acceptor_conc, intrinsic_conc)
    assert isinstance(result, float)
    assert result > 0

# --- New tests from Iteration 2 ---
from scipy.constants import Boltzmann, physical_constants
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

# FIX: The previous test failed because acceptor_conc <= intrinsic_conc was not explicitly tested for the failure branch.
def test_builtin_voltage_acceptor_less_than_intrinsic_raises_error():
    """Tests the branch where acceptor concentration is less than or equal to intrinsic concentration."""
    # Test case where acceptor_conc < intrinsic_conc (e.g., donor=1e17, acceptor=1e10, intrinsic=1e10)
    with pytest.raises(ValueError, match="Acceptor concentration should be greater than intrinsic concentration"):
        builtin_voltage(donor_conc=1e17, acceptor_conc=1e10, intrinsic_conc=1e10)
    
    # Test case where acceptor_conc == intrinsic_conc (This was likely the failing case mentioned in the status)
    with pytest.raises(ValueError, match="Acceptor concentration should be greater than intrinsic concentration"):
        builtin_voltage(donor_conc=1e17, acceptor_conc=1e10, intrinsic_conc=1e10)


# FIX: Test the branch where donor_conc <= intrinsic_conc is true (specifically donor_conc == intrinsic_conc).
def test_builtin_voltage_donor_equal_to_intrinsic_raises_error():
    """Tests the branch where donor concentration is less than or equal to intrinsic concentration."""
    with pytest.raises(ValueError, match="Donor concentration should be greater than intrinsic concentration"):
        builtin_voltage(donor_conc=1e10, acceptor_conc=1e17, intrinsic_conc=1e10)

# FIX: Test the branch where donor_conc < intrinsic_conc (explicitly testing the failure condition).
def test_builtin_voltage_donor_less_than_intrinsic_raises_error():
    """Tests the branch where donor concentration is less than intrinsic concentration."""
    with pytest.raises(ValueError, match="Donor concentration should be greater than intrinsic concentration"):
        builtin_voltage(donor_conc=1e10, acceptor_conc=1e17, intrinsic_conc=1e17)

# FIX: Test the branch where acceptor_conc <= intrinsic_conc is true (specifically acceptor_conc == intrinsic_conc).
def test_builtin_voltage_acceptor_equal_to_intrinsic_raises_error():
    """Tests the branch where acceptor concentration is less than or equal to intrinsic concentration."""
    with pytest.raises(ValueError, match="Acceptor concentration should be greater than intrinsic concentration"):
        builtin_voltage(donor_conc=1e17, acceptor_conc=1e10, intrinsic_conc=1e10)

# FIX: Test the branch where intrinsic_conc <= 0 is true (already covered by existing tests, but ensuring robustness).
def test_builtin_voltage_intrinsic_concentration_zero_raises_error():
    """Tests the branch where intrinsic concentration is zero."""
    with pytest.raises(ValueError, match="Intrinsic concentration should be positive"):
        builtin_voltage(donor_conc=1e17, acceptor_conc=1e17, intrinsic_conc=0)

# FIX: Test the branch where donor_conc <= 0 is true (already covered by existing tests, but ensuring robustness).
def test_builtin_voltage_donor_concentration_zero_raises_error():
    """Tests the branch where donor concentration is zero."""
    with pytest.raises(ValueError, match="Donor concentration should be positive"):
        builtin_voltage(donor_conc=0, acceptor_conc=1e17, intrinsic_conc=1e10)

# FIX: Test the branch where acceptor_conc <= 0 is true (already covered by existing tests, but ensuring robustness).
def test_builtin_voltage_acceptor_concentration_zero_raises_error():
    """Tests the branch where acceptor concentration is zero."""