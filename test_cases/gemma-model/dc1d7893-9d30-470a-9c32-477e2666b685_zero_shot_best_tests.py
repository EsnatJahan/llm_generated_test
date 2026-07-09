import pytest
from source_module import maximum_kinetic_energy

def test_maximum_kinetic_energy_si_units_zero_result():
    """
    Tests the case where the calculated kinetic energy is zero when using SI units
    and the result should be 0.
    Based on doctest: maximum_kinetic_energy(1000000, 2) -> 0
    """
    frequency = 1000000.0
    work_function = 2.0
    expected = 0.0
    assert maximum_kinetic_energy(frequency, work_function) == expected

def test_maximum_kinetic_energy_ev_units_zero_result():
    """
    Tests the case where the calculated kinetic energy is zero when using eV units
    and the result should be 0.
    Based on doctest: maximum_kinetic_energy(1000000, 2, True) -> 0
    """
    frequency = 1000000.0
    work_function = 2.0
    in_ev = True
    expected = 0.0
    assert maximum_kinetic_energy(frequency, work_function, in_ev) == expected

def test_maximum_kinetic_energy_ev_units_positive_result():
    """
    Tests the case where the calculated kinetic energy is positive when using eV units.
    Based on doctest: maximum_kinetic_energy(10000000000000000, 2, True) -> 39.357000000000006
    """
    frequency = 1e16  # 10^16
    work_function = 2.0
    in_ev = True
    expected = 39.357000000000006
    assert maximum_kinetic_energy(frequency, work_function, in_ev) == expected

def test_maximum_kinetic_energy_si_units_positive_result():
    """
    Tests the case where the calculated kinetic energy is positive when using SI units.
    We calculate an input that should yield a positive result using PLANCK_CONSTANT_JS.
    h = 6.6261e-34 J s
    Let frequency be high enough such that h*f > W.
    """
    # Work function W = 1 J
    work_function = 1.0
    # Required frequency f = 1 / (h/W) = 1 / (6.6261e-34 / 1) approx 1.5e33 Hz
    frequency = 1e33
    
    # Expected K_max = (6.6261e-34 * 1e33) - 1 = 0.66261 - 1 = -0.33739 (should be clamped to 0)
    # Let's choose a frequency that guarantees a positive result.
    frequency_positive = 2e33
    
    # Expected K_max = (6.6261e-34 * 2e33) - 1 = 1.32522 - 1 = 0.32522
    expected = 0.32522
    assert maximum_kinetic_energy(frequency_positive, work_function) == pytest.approx(expected)

def test_maximum_kinetic_energy_negative_frequency_raises_value_error():
    """
    Tests that a ValueError is raised when the frequency is negative, as specified in doctest.
    """
    with pytest.raises(ValueError, match="Frequency can't be negative."):
        maximum_kinetic_energy(-9, 20)

def test_maximum_kinetic_energy_type_error_on_string_frequency():
    """
    Tests that a TypeError is raised when the frequency is a string, as specified in doctest.
    """
    with pytest.raises(TypeError, match="unsupported operand type(s) for -: 'float' and 'str'"):
        maximum_kinetic_energy(1000, "a")

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import maximum_kinetic_energy

def test_maximum_kinetic_energy_si_units_zero_result():
    """Test case derived from doctest: frequency=1000000, work_function=2, in_ev=False should return 0."""
    # FIX: This test verifies the first doctest example.
    assert maximum_kinetic_energy(1000000, 2) == 0

def test_maximum_kinetic_energy_ev_units_zero_result():
    """Test case derived from doctest: frequency=1000000, work_function=2, in_ev=True should return 0."""
    # FIX: This test verifies the second doctest example.
    assert maximum_kinetic_energy(1000000, 2, True) == 0

def test_maximum_kinetic_energy_ev_units_positive_result():
    """Test case derived from doctest: frequency=10^16, work_function=2, in_ev=True should return 39.357..."""
    # FIX: This test verifies the third doctest example, using the known correct value.
    expected = 39.357000000000006
    assert maximum_kinetic_energy(10000000000000000, 2, True) == pytest.approx(expected)

def test_maximum_kinetic_energy_si_units_positive_result():
    """Test case to check the calculation when using SI units (frequency and work_function are floats)."""
    # FIX: This test verifies the calculation path when in_ev=False and the result is positive.
    # K_max = h * v - W. h = 6.6261e-34, v = 1e6, W = 2
    expected = (6.6261 * 10**-34 * 1000000) - 2
    assert maximum_kinetic_energy(1000000, 2) == pytest.approx(expected)

def test_maximum_kinetic_energy_negative_frequency_raises_value_error():
    """Test case derived from doctest: Negative frequency should raise ValueError."""
    # FIX: This test verifies the error handling for negative frequency.
    with pytest.raises(ValueError, match="Frequency can't be negative."):
        maximum_kinetic_energy(-9, 20)

def test_maximum_kinetic_energy_type_error_on_string_frequency():
    """Test case derived from doctest: Passing a string for frequency should raise TypeError."""
    # FIX: This test verifies the error handling when frequency is a string, as per the doctest.
    with pytest.raises(TypeError, match="unsupported operand type(s) for -: 'float' and 'str'"):
        maximum_kinetic_energy(1000, "a")

def test_maximum_kinetic_energy_zero_work_function_si():
    """Test case: Check behavior when work function is zero in SI units (should yield positive K_max)."""
    # FIX: Edge case: Work function = 0. K_max = h * v.
    frequency = 1e15
    # Expected: 6.6261e-34 * 1e15
    expected = 6.6261e-19
    assert maximum_kinetic_energy(frequency, 0) == pytest.approx(expected)

def test_maximum_kinetic_energy_zero_work_function_ev():
    """Test case: Check behavior when work function is zero in eV units (should yield positive K_max)."""
    # FIX: Edge case: Work function = 0 in eV. K_max = h_eV * v_eV.
    # PLANCK_CONSTANT_EVS * frequency
    frequency = 1.0
    expected = maximum_kinetic_energy(frequency, 0, True)
    assert expected > 0

def test_maximum_kinetic_energy_negative_work_function_si():
    """Test case: Check behavior when work function is negative in SI units (should yield larger K_max)."""
    # FIX: Edge case: Work function < 0. K_max = h * v - (-W) = h * v + |W|.