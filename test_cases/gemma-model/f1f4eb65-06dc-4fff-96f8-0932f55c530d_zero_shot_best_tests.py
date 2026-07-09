# no tests generated

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import reynolds_number

def test_reynolds_number_positive_inputs_match_doctests():
    """
    Test case to verify the function returns the expected values provided in the doctests
    for valid positive inputs.
    """
    # FIX: Testing the exact values provided in the docstrings to ensure core calculation is correct.
    assert reynolds_number(900, 2.5, 0.05, 0.4) == 281.25
    assert reynolds_number(450, 3.86, 0.078, 0.23) == 589.0695652173912
    assert reynolds_number(234, -4.5, 0.3, 0.44) == 717.9545454545454

def test_reynolds_number_zero_density_raises_value_error():
    """
    Test case to verify that passing zero for density correctly raises a ValueError,
    as specified in the doctests.
    """
    # FIX: Testing the boundary condition where density is exactly zero, which should trigger the ValueError check.
    with pytest.raises(ValueError, match="please ensure that density, diameter and viscosity are positive"):
        reynolds_number(0, 2, 0.1, 0.1)

def test_reynolds_number_negative_diameter_raises_value_error():
    """
    Test case to verify that passing a negative diameter correctly raises a ValueError.
    """
    # FIX: Testing a negative diameter to ensure the check `diameter <= 0` is correctly triggered.
    with pytest.raises(ValueError, match="please ensure that density, diameter and viscosity are positive"):
        reynolds_number(100, 1, -0.1, 0.1)

def test_reynolds_number_negative_viscosity_raises_value_error():
    """
    Test case to verify that passing a negative viscosity correctly raises a ValueError.
    """
    # FIX: Testing a negative viscosity to ensure the check `viscosity <= 0` is correctly triggered.
    with pytest.raises(ValueError, match="please ensure that density, diameter and viscosity are positive"):
        reynolds_number(100, 1, 0.1, -0.1)

def test_reynolds_number_zero_velocity_returns_zero():
    """
    Test case to verify that if velocity is zero, the Reynolds number is zero,
    provided other inputs are positive.
    """
    # FIX: Testing the edge case where velocity is zero. The formula is (p * |V| * D) / mu.
    assert reynolds_number(1000, 0.0, 0.1, 0.1) == 0.0

def test_reynolds_number_negative_velocity_uses_absolute_value():
    """
    Test case to verify that the velocity is treated as its absolute value in the calculation,
    as indicated by `abs(velocity)` in the implementation.
    """
    # FIX: Testing a negative velocity to confirm the use of abs() on velocity.
    # Expected: (100 * |-5| * 0.1) / 0.1 = (100 * 5 * 0.1) / 0.1 = 50
    assert reynolds_number(100, -5.0, 0.1, 0.1) == 50.0

def test_reynolds_number_large_values():
    """
    Test case to check the calculation with large positive inputs to ensure numerical stability
    and correct scaling.
    """
    # FIX: Testing large numbers to ensure the multiplication and division work correctly.
    # Calculation: (1e6 * 100 * 1) / 0.001 = 1e8 / 1e-3 = 1e11
    assert reynolds_number(1e6, 100.0, 1.0, 0.001) == 1e11