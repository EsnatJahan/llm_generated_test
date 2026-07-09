import pytest
from source_module import maximum_kinetic_energy

def test_maximum_kinetic_energy_zero_result_si_units():
    """Tests the case where the calculated kinetic energy is zero when using SI units."""
    # Based on documentation: maximum_kinetic_energy(1000000, 2) -> 0
    assert maximum_kinetic_energy(1000000, 2) == 0.0

def test_maximum_kinetic_energy_zero_result_ev_units():
    """Tests the case where the calculated kinetic energy is zero when using eV units."""
    # Based on documentation: maximum_kinetic_energy(1000000, 2, True) -> 0
    assert maximum_kinetic_energy(1000000, 2, in_ev=True) == 0.0

def test_maximum_kinetic_energy_positive_result_ev_units():
    """Tests a case where the calculated kinetic energy is positive when using eV units."""
    # Based on documentation: maximum_kinetic_energy(10000000000000000, 2, True) -> 39.357000000000006
    expected_value = 39.357000000000006
    actual_value = maximum_kinetic_energy(10**16, 2, in_ev=True)
    assert actual_value == pytest.approx(expected_value)

def test_maximum_kinetic_energy_negative_frequency_raises_value_error():
    """Tests that a negative frequency raises a ValueError."""
    with pytest.raises(ValueError, match="Frequency can't be negative."):
        maximum_kinetic_energy(-9, 20)

def test_maximum_kinetic_energy_zero_work_function():
    """Tests the case where the work function is zero."""
    # If W=0, K_max = hv. Since hv is positive for positive frequency, result should be positive.
    # Using SI units: K_max = PLANCK_CONSTANT_JS * frequency
    frequency = 100.0
    expected_si = maximum_kinetic_energy(frequency, 0.0)
    assert expected_si > 0.0

def test_maximum_kinetic_energy_zero_frequency():
    """Tests the case where the frequency is zero."""
    # If frequency is 0, K_max = max(0, 0 - W) = 0 (since W > 0 typically)
    work_function = 5.0
    assert maximum_kinetic_energy(0.0, work_function) == 0.0

def test_maximum_kinetic_energy_negative_work_function():
    """Tests the case where the work function is negative (unphysical but tests logic)."""
    # If W is negative, K_max = max(hv - W, 0). Since -W is positive, K_max should be positive.
    frequency = 100.0
    work_function = -5.0
    expected_si = maximum_kinetic_energy(frequency, work_function)
    assert expected_si > 0.0

def test_maximum_kinetic_energy_type_error_on_string_work_function():
    """Tests that passing a string for work_function raises a TypeError."""
    with pytest.raises(TypeError, match="unsupported operand type(s) for -: 'float' and 'str'"):
        maximum_kinetic_energy(1000, "a")

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import maximum_kinetic_energy

def test_maximum_kinetic_energy_si_units_positive_result():
    # FIX: Test the core calculation path when in_ev is False, ensuring the formula K_max = hv - W is applied correctly and max(..., 0) handles non-emission cases.
    # Based on the docstring example: maximum_kinetic_energy(10000000000000000, 2, True) -> 39.357000000000006
    # We need a test for the SI unit case (in_ev=False) that yields a positive result.
    # Since PLANCK_CONSTANT_JS is very small, we need a very high frequency to get a non-zero result, or a very small work function.
    # Let's use values that should result in a positive kinetic energy in Joules.
    # K_max = (6.6261e-34 * f) - W
    frequency = 1e18  # High frequency
    work_function = 1e-30  # Very small work function
    # Expected calculation: (6.6261e-34 * 1e18) - 1e-30 = 6.6261e-16 - 1e-30. This will be positive.
    expected_result = (6.6261 * 10**-34 * frequency) - work_function
    assert maximum_kinetic_energy(frequency, work_function) == pytest.approx(expected_result)

def test_maximum_kinetic_energy_si_units_zero_result():
    # FIX: Test the boundary condition where K_max should be exactly 0 (hv = W).
    # We need to calculate the frequency required to exactly cancel the work function in SI units.
    # f = W / h
    work_function = 1e-30
    frequency = work_function / (6.6261 * 10**-34)
    assert maximum_kinetic_energy(frequency, work_function) == 0.0

def test_maximum_kinetic_energy_ev_units_zero_result():
    # FIX: Test the boundary condition where K_max should be exactly 0 when in_ev=True (h*v_eV = W_eV).
    # Based on docstring: maximum_kinetic_energy(1000000, 2, True) -> 0
    # This implies PLANCK_CONSTANT_EVS * 1000000 = 2 (or close enough for the test structure).
    # Since the docstring implies 0, we test a case that should result in 0.
    # We calculate the frequency needed for K_max = 0: f = W / E_vs
    work_function = 2.0
    frequency = work_function / (4.1357 * 10**-15)
    assert maximum_kinetic_energy(frequency, work_function, in_ev=True) == 0.0

def test_maximum_kinetic_energy_ev_units_positive_result():
    # FIX: Test a case where K_max > 0 when in_ev=True, ensuring the max function correctly returns the positive difference.
    # Based on docstring: maximum_kinetic_energy(10000000000000000, 2, True) -> 39.357000000000006
    frequency = 1e16
    work_function = 2.0
    # Expected: (4.1357e-15 * 1e16) - 2 = 41.357 - 2 = 39.357
    expected_result = (4.1357 * 10**-15 * frequency) - work_function
    assert maximum_kinetic_energy(frequency, work_function, in_ev=True) == pytest.approx(39.357000000000006)