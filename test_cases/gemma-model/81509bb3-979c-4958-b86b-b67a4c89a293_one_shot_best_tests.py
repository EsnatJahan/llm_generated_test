import pytest
from source_module import pay

def test_pay_doc_test_case_one():
    """Tests the first example provided in the docstring: pay(41, 1) should be 41.5."""
    assert pay(41, 1) == 41.5

def test_pay_doc_test_case_two():
    """Tests the second example provided in the docstring: pay(65, 19) should be 1472.5."""
    assert pay(65, 19) == 1472.5

def test_pay_doc_test_case_three():
    """Tests the third example provided in the docstring: pay(10, 1) should be 10.0."""
    assert pay(10, 1) == 10.0

def test_pay_normal_case_no_overtime():
    """Tests a case where hours worked is less than the standard hours (40), resulting in no overtime."""
    # 10 hours worked, $10/hr rate. Normal pay = 10 * 10 = 100. Overtime = 0. Result = 100.0
    assert pay(10, 10, hours=40) == 100.0

def test_pay_normal_case_with_overtime():
    """Tests a case with overtime where hours worked exceeds the standard hours (40)."""
    # 41 hours worked, $1/hr rate. Normal pay = 41 * 1 = 41. Overtime = 1. Overtime pay = 1 * 1 / 2 = 0.5. Total = 41.5
    assert pay(41, 1, hours=40) == 41.5

def test_pay_boundary_case_exactly_standard_hours():
    """Tests the boundary condition where hours worked equals the standard hours (40), resulting in no overtime."""
    # 40 hours worked, $20/hr rate. Normal pay = 40 * 20 = 800. Overtime = 0. Result = 800.0
    assert pay(40, 20, hours=40) == 800.0

def test_pay_edge_case_zero_hours_worked():
    """Tests the edge case where zero hours are worked."""
    # 0 hours worked, any rate. Normal pay = 0. Overtime = 0. Result = 0.0
    assert pay(0, 50, hours=40) == 0.0

def test_pay_edge_case_zero_pay_rate():
    """Tests the edge case where the pay rate is zero."""
    # 41 hours worked, $0/hr rate. Normal pay = 0. Overtime = 1. Overtime pay = 1 * 0 / 2 = 0. Total = 0.0
    assert pay(41, 0, hours=40) == 0.0

def test_pay_float_inputs():
    """Tests the function with float inputs for hours_worked, pay_rate, and hours."""
    # 41.5 hours worked, $2.5/hr rate, standard 40 hours.
    # Normal pay = 41.5 * 2.5 = 103.75
    # Overtime = 1.5. Overtime pay = 1.5 * 2.5 / 2 = 1.875
    # Total = 103.75 + 1.875 = 105.625
    assert pay(41.5, 2.5, hours=40) == 105.625

def test_pay_integer_inputs():
    """Tests the function with integer inputs."""
    # 65 hours worked, $19/hr rate, standard 40 hours.
    # Normal pay = 65 * 19 = 1235
    # Overtime = 25. Overtime pay = 25 * 19 / 2 = 237.5
    # Total = 1235 + 237.5 = 1472.5 (Matches doc test)