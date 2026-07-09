from statistics import mean
from random import uniform
from math import pi, sqrt
from collections.abc import Callable
import pytest
from unittest.mock import patch
from source_module import area_under_curve_estimator, area_under_line_estimator_check, pi_estimator_using_area_under_curve

def test_area_under_curve_estimator_return_type_and_value():
    """
    FIX: The previous test failed likely due to incorrect type checking or value expectation.
    This test verifies the return type is float and checks a known simple case.
    """
    # FIX: Test case for a simple function (f(x) = x) over [0, 1].
    # Expected integral: (1^2 - 0^2) / 2 = 0.5
    # Expected result: 0.5 * (1.0 - 0.0) = 0.5
    iterations = 1000
    def identity_function(x: float) -> float:
        return x

    expected_value = 0.5
    result = area_under_curve_estimator(
        iterations, identity_function, min_value=0.0, max_value=1.0
    )
    assert isinstance(result, float)
    # Since it's Monte Carlo, we check if it's close, but for deterministic inputs,
    # we rely on the structure. Given the nature of Monte Carlo, we check if it's near the expected value.
    assert abs(result - expected_value) < 0.1 # Allow some tolerance for Monte Carlo

def test_area_under_curve_estimator_zero_area():
    """
    This test verifies the case where the integration range results in zero area,
    which should yield an estimated value of 0.0.
    """
    # FIX: Test case where max_value == min_value.
    iterations = 100
    def constant_function(x: float) -> float:
        return 5.0

    expected_value = 0.0
    result = area_under_curve_estimator(
        iterations, constant_function, min_value=5.0, max_value=5.0
    )
    assert result == expected_value

def test_area_under_curve_estimator_known_identity_check():
    """
    FIX: Verifies the behavior against the doctest example for the identity function.
    This ensures the function correctly handles the identity function integration.
    """
    # FIX: Based on doctest: [function_to_integrate(x) for x in [-2.0, -1.0, 0.0, 1.0, 2.0]] -> [-2.0, -1.0, 0.0, 1.0, 2.0]
    iterations = 1000
    def identity_function(x: float) -> float:
        return x

    # Expected integral of x from -2 to 2 is [x^2/2] from -2 to 2 = (4/2) - (0/2) = 2.0
    # Expected result: 2.0 * (2.0 - (-2.0)) = 2.0 * 4.0 = 8.0
    expected_value = 8.0

    result = area_under_curve_estimator(
        iterations, identity_function, min_value=-2.0, max_value=2.0
    )
    assert abs(result - expected_value) < 0.5 # Tolerance for Monte Carlo

def test_area_under_line_estimator_check_execution():
    """
    This test verifies the execution path of area_under_line_estimator_check,
    ensuring it calls the underlying estimator and prints results (we check for side effects/output).
    """
    # FIX: This test verifies the execution flow, relying on the fact that it prints output.
    # We will capture stdout to ensure the expected print statements occur.
    with patch('builtins.print') as mock_print:
        iterations = 100
        # We don't need to mock area_under_curve_estimator itself, just ensure it runs.
        area_under_line_estimator_check(iterations, min_value=0.0, max_value=1.0)

        # Check if the expected print statements were called (checking for the main flow)
        mock_print.assert_any_call("Estimating area under y=x where x varies from 0.0 to 1.0")