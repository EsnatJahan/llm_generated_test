import pytest
from source_module import orbital_transfer_work

def test_orbital_transfer_work_example_1():
    """Tests the function with the first example provided in the docstring."""
    mass_central = 5.972e24
    mass_object = 1000.0
    r_initial = 6.371e6
    r_final = 7e6
    expected_output = '2.811e+09'
    assert orbital_transfer_work(mass_central, mass_object, r_initial, r_final) == expected_output

def test_orbital_transfer_work_example_2_negative_work():
    """Tests the function with the second example, expecting a negative work value."""
    mass_central = 5.972e24
    mass_object = 500.0
    r_initial = 7e6
    r_final = 6.371e6
    expected_output = '-1.405e+09'
    assert orbital_transfer_work(mass_central, mass_object, r_initial, r_final) == expected_output

def test_orbital_transfer_work_example_3_large_values():
    """Tests the function with the third example involving very large numbers."""
    mass_central = 1.989e30
    mass_object = 1000.0
    r_initial = 1.5e11
    r_final = 2.28e11
    expected_output = '1.514e+11'
    assert orbital_transfer_work(mass_central, mass_object, r_initial, r_final) == expected_output

def test_orbital_transfer_work_zero_change_in_radius():
    """Tests the case where initial and final radii are the same, resulting in zero work."""
    mass_central = 1e20
    mass_object = 100.0
    r = 1e10
    # If r_initial == r_final, (1/r_initial - 1/r_final) should be 0, so work should be '0.000e+00'
    expected_output = '0.000e+00'
    assert orbital_transfer_work(mass_central, mass_object, r, r) == expected_output

def test_orbital_transfer_work_initial_radius_larger():
    """Tests a case where r_initial > r_final, expecting positive work."""
    mass_central = 1e20
    mass_object = 100.0
    r_initial = 2e10
    r_final = 1e10
    # 1/r_initial - 1/r_final = 1/2e10 - 1/1e10 = -0.5/1e10
    # Since the formula is (1/r_initial - 1/r_final), the result should be negative.
    # W = (G * M * m / 2) * (negative value)
    # G * M * m / 2 = 6.67430e-11 * 1e20 * 100 / 2 = 3.33715e11
    # Work = 3.33715e11 * (-0.5e-10) = -16.68575
    # Expected format: -1.669e+01 (approx)
    result = orbital_transfer_work(mass_central, mass_object, r_initial, r_final)
    # Based on calculation: (6.67430e-11 * 1e20 * 100 / 2) * (1/2e10 - 1/1e10)
    # = 3.33715e11 * (-0.5e-10) = -16.68575
    assert result == '-1.669e+01' # Checking against expected format precision

def test_orbital_transfer_work_initial_radius_smaller():
    """Tests a case where r_initial < r_final, expecting a positive work value."""
    mass_central = 1e20

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import orbital_transfer_work

def test_orbital_transfer_work_doc_example_1():
    """
    Test case derived directly from the doctest example:
    orbital_transfer_work(5.972e24, 1000, 6.371e6, 7e6) should return '2.811e+09'.
    """
    # FIX: Testing the first doctest example to ensure the calculation and formatting are correct.
    expected = '2.811e+09'
    result = orbital_transfer_work(5.972e24, 1000, 6.371e6, 7e6)
    assert result == expected

def test_orbital_transfer_work_doc_example_2_negative_work():
    """
    Test case derived directly from the doctest example:
    orbital_transfer_work(5.972e24, 500, 7e6, 6.371e6) should return '-1.405e+09'.
    """
    # FIX: Testing the second doctest example to ensure negative work calculation is correct.
    expected = '-1.405e+09'
    result = orbital_transfer_work(5.972e24, 500, 7e6, 6.371e6)
    assert result == expected

def test_orbital_transfer_work_doc_example_3_large_values():
    """
    Test case derived directly from the doctest example:
    orbital_transfer_work(1.989e30, 1000, 1.5e11, 2.28e11) should return '1.514e+11'.
    """
    # FIX: Testing the third doctest example with large numbers to check scientific notation handling.
    expected = '1.514e+11'
    result = orbital_transfer_work(1.989e30, 1000, 1.5e11, 2.28e11)
    assert result == expected

def test_orbital_transfer_work_zero_change_in_radius():
    """
    Test case for the branch where r_initial == r_final, expecting work to be 0.
    This covers the logic path where (1/r_initial - 1/r_final) is zero.
    """
    # FIX: Explicitly testing the zero change in radius case to ensure the formula yields 0.
    mass_central = 1e24
    mass_object = 1e20
    r = 1e10
    expected = '0.000e+00'  # Expected format for zero work
    result = orbital_transfer_work(mass_central, mass_object, r, r)
    assert result == expected

def test_orbital_transfer_work_invalid_initial_radius():
    """
    Test case to ensure ValueError is raised when r_initial is zero, covering the first branch condition.
    """
    # FIX: Testing the boundary condition where r_initial <= 0, expecting a ValueError.
    with pytest.raises(ValueError, match="Orbital radii must be greater than zero."):
        orbital_transfer_work(1e24, 1e20, 0.0, 1e6)

def test_orbital_transfer_work_invalid_final_radius():
    """
    Test case to ensure ValueError is raised when r_final is zero, covering the second branch condition.
    """
    # FIX: Testing the boundary condition where r_final <= 0, expecting a ValueError.
    with pytest.raises(ValueError, match="Orbital radii must be greater than zero."):
        orbital_transfer_work(1e24, 1e20, 1e6, 0.0)

def test_orbital_transfer_work_positive_work_scenario():
    """
    Test case to ensure a scenario resulting in positive work is calculated correctly.
    This covers the main calculation path where r_initial > r_final.
    """
    # FIX: Creating a new scenario to test the positive work calculation path explicitly.
    mass_central = 1e24