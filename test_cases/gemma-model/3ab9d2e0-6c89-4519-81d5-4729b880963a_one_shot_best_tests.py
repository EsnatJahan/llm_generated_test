import pytest
from source_module import present_value

def test_present_value_known_case_1():
    """Tests the present_value function with the first known example."""
    # present_value(0.13, [10, 20.70, -293, 297]) -> 4.69
    assert present_value(0.13, [10, 20.70, -293, 297]) == 4.69

def test_present_value_known_case_2():
    """Tests the present_value function with the second known example."""
    # present_value(0.07, [-109129.39, 30923.23, 15098.93, 29734,39]) -> -42739.63
    assert present_value(0.07, [-109129.39, 30923.23, 15098.93, 29734, 39]) == -42739.63

def test_present_value_known_case_3():
    """Tests the present_value function with the third known example."""
    # present_value(0.07, [109129.39, 30923.23, 15098.93, 29734,39]) -> 175519.15
    assert present_value(0.07, [109129.39, 30923.23, 15098.93, 29734, 39]) == 175519.15

def test_present_value_zero_discount_rate():
    """Tests present_value when the discount rate is zero."""
    # If rate is 0, PV should be the sum of cash flows (rounded to 2 decimal places)
    cash_flows = [100.0, 200.0]
    # PV = 100/1 + 200/1 = 300.00
    assert present_value(0.0, cash_flows) == 300.00

def test_present_value_empty_cash_flows_raises_value_error():
    """Tests that a ValueError is raised when cash_flows list is empty."""
    with pytest.raises(ValueError, match="Cash flows list cannot be empty"):
        present_value(0.05, [])

def test_present_value_negative_discount_rate_raises_value_error():
    """Tests that a ValueError is raised when discount_rate is negative."""
    with pytest.raises(ValueError, match="Discount rate cannot be negative"):
        present_value(-0.01, [10, 20])

def test_present_value_single_cash_flow():
    """Tests present_value with only one cash flow."""
    # PV = cash_flow / (1 + 0)^0 = cash_flow / 1 = cash_flow
    assert present_value(0.10, [500.0]) == 500.00

def test_present_value_with_negative_cash_flows():
    """Tests present_value when cash flows include negative values."""
    # PV = -10 / (1 + 0.1) ** 0 = -10.00
    assert present_value(0.10, [-10.0]) == -10.00

def test_present_value_high_discount_rate():
    """Tests present_value with a high discount rate."""
    # PV = 10 / (1 + 0.5)^0 = 10.00
    assert present_value(0.5, [10.0]) == 10.00