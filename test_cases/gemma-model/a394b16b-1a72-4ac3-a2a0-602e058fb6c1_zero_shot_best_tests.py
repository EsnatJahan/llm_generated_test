from unittest.mock import call
from statistics import mean
from random import uniform
from math import pi, sqrt
from collections.abc import Callable
import pytest
from unittest.mock import patch
from source_module import area_under_curve_estimator, area_under_line_estimator_check, pi_estimator_using_area_under_curve

def test_area_under_curve_estimator_normal_case():
    """
    Test area_under_curve_estimator with a simple function (f(x) = x) over [0, 1].
    Expected integral: (1^2 - 0^2) / 2 = 0.5.
    Expected estimated value: 0.5.
    """
    iterations = 10000
    def identity_function(x: float) -> float:
        return x

    # Since uniform is used inside, we rely on the Monte Carlo approximation.
    # We expect the result to be close to the expected value (0.5).
    estimated_value = area_under_curve_estimator(
        iterations, identity_function, min_value=0.0, max_value=1.0
    )
    
    # Check if the result is reasonably close to the expected value 0.5
    assert abs(estimated_value - 0.5) < 0.1

def test_area_under_curve_estimator_different_bounds():
    """
    Test area_under_curve_estimator with different bounds and a simple function (f(x) = x).
    Expected integral: (2^2 - 0^2) / 2 = 2.0.
    Expected estimated value: 2.0.
    """
    iterations = 10000
    def identity_function(x: float) -> float:
        return x

    estimated_value = area_under_curve_estimator(
        iterations, identity_function, min_value=0.0, max_value=2.0
    )
    
    # Check if the result is reasonably close to the expected value 2.0
    assert abs(estimated_value - 2.0) < 0.1

def test_area_under_line_estimator_check_execution():
    """
    Test area_under_line_estimator_check execution flow.
    This test verifies that the function runs without error and prints output,
    as it relies on calling area_under_curve_estimator internally.
    We capture stdout to ensure the expected print statements occur.
    """
    iterations = 1000
    
    # We patch area_under_curve_estimator to control its output for deterministic testing
    with patch('source_module.area_under_curve_estimator', return_value=1.5) as mock_area:
        with patch('builtins.print') as mock_print:
            area_under_line_estimator_check(iterations, min_value=0.0, max_value=1.0)
            
            # Verify area_under_curve_estimator was called correctly
            mock_area.assert_called_once_with(
                iterations, 
                lambda x: x,  # identity_function
                0.0, 
                1.0
            )
            
            # Verify print calls (checking for expected output structure)
            calls = [call[0][0] for call in mock_print.call_args_list]
            assert "Estimating area under y=x where x varies from 0.0 to 1.0" in calls
            assert "Estimated value is 1.5" in calls
            assert "Expected value is 0.5" in calls # Expected value for y=x on [0,1] is (1*1 - 0*0)/2 = 0.5
            assert "Total error is 1.0" in calls # abs(1.5 - 0.5) = 1.0


def test_pi_estimator_using_area_under_curve_execution():
    """
    Test pi_estimator_using_area_under_curve execution flow.
    This test verifies that the function runs and calls area_under_curve_estimator
    with the correct function and bounds, relying on the doctest for expected pi value.
    """
    iterations = 10000
    
    # We patch area_under_curve_estimator to return a value that allows us to check the print output structure