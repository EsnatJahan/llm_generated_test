import pytest
from source_module import present_value

def test_present_value_standard_case_1():
    """
    Tests the present_value function with the first example provided in the docstring.
    """
    discount_rate = 0.13
    cash_flows = [10, 20.70, -293, 297]
    expected_value = 4.69
    assert present_value(discount_rate, cash_flows) == expected_value

def test_present_value_standard_case_2():
    """
    Tests the present_value function with the second example provided in the docstring.
    """
    discount_rate = 0.07
    cash_flows = [-109129.39, 30923.23, 15098.93, 29734, 39]
    expected_value = -42739.63
    assert present_value(discount_rate, cash_flows) == expected_value

def test_present_value_standard_case_3():
    """
    Tests the present_value function with the third example provided in the docstring.
    """
    discount_rate = 0.07
    cash_flows = [109129.39, 30923.23, 15098.93, 29734, 39]
    expected_value = 175519.15
    assert present_value(discount_rate, cash_flows) == expected_value

def test_present_value_zero_discount_rate():
    """
    Tests present_value when the discount rate is zero.
    The formula simplifies to the sum of cash flows.
    """
    discount_rate = 0.0
    cash_flows = [100, 200, 300]
    # Expected: 100/1 + 200/1 + 300/1 = 600.00
    expected_value = 600.00
    assert present_value(discount_rate, cash_flows) == expected_value

def test_present_value_empty_cash_flows_raises_value_error():
    """
    Tests that a ValueError is raised when the cash_flows list is empty,
    as specified in the docstring.
    """
    discount_rate = 0.10
    cash_flows = []
    with pytest.raises(ValueError, match="Cash flows list cannot be empty"):
        present_value(discount_rate, cash_flows)

def test_present_value_negative_discount_rate_raises_value_error():
    """
    Tests that a ValueError is raised when the discount_rate is negative,
    as specified in the docstring.
    """
    discount_rate = -0.01
    cash_flows = [10, 20]
    with pytest.raises(ValueError, match="Discount rate cannot be negative"):
        present_value(discount_rate, cash_flows)

def test_present_value_with_negative_cash_flows():
    """
    Tests present_value when the cash flows include negative values.
    """
    discount_rate = 0.10
    cash_flows = [100, -50, 100]
    # Calculation: 100/1 + (-50)/(1.1)^1 + 100/(1.1)^2
    # 100 - 45.4545... + 82.6446... = 137.19
    expected_value = 137.19
    assert present_value(discount_rate, cash_flows) == expected_value

def test_present_value_single_cash_flow():
    """
    Tests present_value with only a single cash flow (index 0).
    """
    discount_rate = 0.05
    cash_flows = [500.0]
    # Expected: 500 / (1 + 0.05)^0 = 500 / 1 = 500.00
    expected_value = 500.00
    assert present_value(discount_rate, cash_flows)