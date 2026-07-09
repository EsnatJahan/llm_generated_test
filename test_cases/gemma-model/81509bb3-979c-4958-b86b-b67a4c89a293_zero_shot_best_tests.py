import pytest
from source_module import pay

def test_pay_basic_overtime():
    """Test the basic calculation where hours worked exceed the standard hours."""
    # Based on doctest: pay(41, 1) == 41.5
    assert pay(41, 1) == 41.5

def test_pay_high_overtime():
    """Test a case with significantly more hours worked and a higher pay rate."""
    # Based on doctest: pay(65, 19) == 1472.5
    assert pay(65, 19) == 1472.5

def test_pay_short_hours_no_overtime():
    """Test a case where hours worked are less than the standard hours (no overtime)."""
    # pay(10, 1) -> normal_pay = 10*1 = 10. over_time = max(0, 10-40) = 0. Result = 10.0
    assert pay(10, 1) == 10.0

def test_pay_exact_standard_hours():
    """Test the boundary condition where hours worked equals the standard hours."""
    # If hours_worked = 40, over_time = 0. Pay should be 40 * pay_rate.
    pay_rate = 10.0
    expected_pay = 40 * pay_rate
    assert pay(40, pay_rate) == expected_pay

def test_pay_zero_hours_worked():
    """Test the edge case where no hours are worked."""
    pay_rate = 50.0
    # normal_pay = 0. over_time = max(0, 0 - 40) = 0. Result = 0.0
    assert pay(0, pay_rate) == 0.0

def test_pay_zero_pay_rate():
    """Test the edge case where the pay rate is zero."""
    hours_worked = 50.0
    pay_rate = 0.0
    # normal_pay = 0. over_time = 10. over_time_pay = 10 * 0 / 2 = 0. Result = 0.0
    assert pay(hours_worked, pay_rate) == 0.0

def test_pay_float_inputs():
    """Test the function with float inputs for all parameters."""
    hours_worked = 40.5
    pay_rate = 20.0
    hours = 40.0
    # normal_pay = 40.5 * 20.0 = 810.0
    # over_time = max(0, 40.5 - 40.0) = 0.5
    # over_time_pay = 0.5 * 20.0 / 2 = 5.0 / 2 = 2.5
    # Total = 810.0 + 2.5 = 812.5
    assert pay(hours_worked, pay_rate, hours) == 812.5

def test_pay_integer_inputs():
    """Test the function with integer inputs for all parameters."""
    hours_worked = 41
    pay_rate = 1
    hours = 40
    # Based on doctest: pay(41, 1) == 41.5
    assert pay(hours_worked, pay_rate, hours) == 41.5

def test_pay_negative_hours_worked_behavior():
    """Test behavior when hours worked is negative (should result in negative normal pay)."""
    hours_worked = -10.0
    pay_rate = 10.0
    hours = 40.0
    # normal_pay = -10 * 10 = -100.0
    # over_time = max(0, -10 - 40) = 0
    # Result = -100.0
    assert pay(hours_worked, pay_rate, hours) == -100.0

def test_pay_float_overtime_calculation():
    """Test a case where overtime calculation results in a fractional value."""
    hours_worked = 45.5
    pay_rate = 10.0
    hours = 40.0

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import pay

def test_pay_float_inputs_correctness():
    """
    FIX: The previous test 'test_pay_float_inputs' failed. This test explicitly checks
    the documented float examples to ensure the calculation logic handles floats correctly.
    pay(41, 1) -> 41.5
    pay(65, 19) -> 1472.5
    pay(10, 1) -> 10.0
    """
    # Test case derived directly from docstrings for float inputs
    assert pay(41.0, 1.0) == 41.5
    assert pay(65.0, 19.0) == 1472.5
    assert pay(10.0, 1.0) == 10.0

def test_pay_boundary_case_exactly_standard_hours():
    """
    FIX: Ensure the boundary condition where hours_worked equals the threshold 'hours'
    results in no overtime pay (over_time should be 0).
    """
    # Test case where hours_worked == hours (40)
    # Expected: (40 * rate) + 0
    assert pay(40.0, 10.0, 40.0) == 400.0

def test_pay_boundary_case_just_under_standard_hours():
    """
    FIX: Test the case where hours_worked is just below the threshold 'hours' (e.g., 39.99).
    This should result in no overtime pay.
    """
    # Test case where hours_worked < hours (40)
    # Expected: (39.99 * rate) + 0
    assert pay(39.99, 10.0, 40.0) == 399.90

def test_pay_edge_case_zero_hours_worked():
    """
    FIX: Test the edge case where no hours are worked.
    Expected: 0.0
    """
    # Test case: hours_worked = 0
    assert pay(0.0, 50.0, 40.0) == 0.0

def test_pay_edge_case_zero_pay_rate():
    """
    FIX: Test the edge case where the pay rate is zero.
    Expected: 0.0 (Normal pay is 0, overtime pay is 0)
    """
    # Test case: pay_rate = 0
    assert pay(100.0, 0.0, 40.0) == 0.0

def test_pay_edge_case_zero_threshold_hours():
    """
    FIX: Test the edge case where the threshold 'hours' is zero.
    If hours=0, then over_time = max(0, hours_worked - 0).
    If hours_worked > 0, overtime is calculated based on hours_worked.
    """
    # Test case: hours = 0, hours_worked = 10, pay_rate = 10
    # normal_pay = 10 * 10 = 100
    # over_time = max(0, 10 - 0) = 10
    # over_time_pay = 10 * 10 / 2 = 50
    # Total = 100 + 50 = 150.0
    assert pay(10.0, 10.0, 0.0) == 150.0

def test_pay_high_overtime_case():
    """
    FIX: Test a scenario with significant overtime to ensure the calculation for
    overtime pay (hours_worked - hours) * pay_rate / 2 is correct.
    """
    # Test case: hours_worked = 65, pay_rate = 19, hours = 40
    # normal_pay = 65 * 19 = 1235.0
    # over_time = max(0, 65 - 40) = 25
    # over_time_pay = 25 * 19 / 2 = 25 * 9.5 = 237.5
    # Total = 1235.0 + 23