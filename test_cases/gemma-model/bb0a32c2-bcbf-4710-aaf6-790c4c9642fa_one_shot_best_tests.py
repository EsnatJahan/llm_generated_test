import pytest
from source_module import equated_monthly_installments

def test_equated_monthly_installments_standard_case_3_years():
    """Test the calculation for a standard principal, rate, and 3 years repayment period."""
    principal = 25000.0
    rate_per_annum = 0.12
    years_to_repay = 3
    expected_result = 830.3577453212793
    result = equated_monthly_installments(principal, rate_per_annum, years_to_repay)
    assert result == pytest.approx(expected_result)

def test_equated_monthly_installments_long_term_case_10_years():
    """Test the calculation for a longer repayment period (10 years)."""
    principal = 25000.0
    rate_per_annum = 0.12
    years_to_repay = 10
    expected_result = 358.67737100646826
    result = equated_monthly_installments(principal, rate_per_annum, years_to_repay)
    assert result == pytest.approx(expected_result)

def test_equated_monthly_installments_zero_principal_raises_exception():
    """Test that an exception is raised when the principal borrowed is zero."""
    with pytest.raises(Exception) as excinfo:
        equated_monthly_installments(0, 0.12, 3)
    assert "Principal borrowed must be > 0" in str(excinfo.value)

def test_equated_monthly_installments_negative_principal_raises_exception():
    """Test that an exception is raised when the principal borrowed is negative."""
    with pytest.raises(Exception) as excinfo:
        equated_monthly_installments(-1000, 0.12, 3)
    assert "Principal borrowed must be > 0" in str(excinfo.value)

def test_equated_monthly_installments_negative_rate_raises_exception():
    """Test that an exception is raised when the rate of interest is negative."""
    with pytest.raises(Exception) as excinfo:
        equated_monthly_installments(25000, -0.01, 3)
    assert "Rate of interest must be >= 0" in str(excinfo.value)

def test_equated_monthly_installments_zero_rate_is_valid():
    """Test case where the interest rate is zero (should still calculate correctly)."""
    principal = 10000.0
    rate_per_annum = 0.0
    years_to_repay = 1
    # If rate is 0, monthly rate is 0. The formula involves division by zero if not handled,
    # but mathematically, if r=0, A = p / n.
    # Here n = 1 * 12 = 12. A = 10000 / 12 = 833.333...
    expected_result = 10000.0 / 12.0
    result = equated_monthly_installments(principal, rate_per_annum, years_to_repay)
    assert result == pytest.approx(expected_result)

def test_equated_monthly_installments_zero_years_raises_exception():
    """Test that an exception is raised when years to repay is zero."""
    with pytest.raises(Exception) as excinfo:
        equated_monthly_installments(25000, 0.12, 0)
    assert "Years to repay must be an integer > 0" in str(excinfo.value)

def test_equated_monthly_installments_negative_years_raises_exception():
    """Test that an exception is raised when years to repay is negative."""
    with pytest.raises(Exception) as excinfo:
        equated_monthly_installments(25000, 0.12, -5)
    assert "Years to repay must be an integer > 0" in str(excinfo.value)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import equated_monthly_installments

def test_equated_monthly_installments_standard_case_3_years():
    """
    Test case based on the doctest example for 3 years.
    Verifies the calculation matches the expected value.
    """
    # FIX: Re-testing the known correct value from the doctest.
    principal = 25000.0
    rate_per_annum = 0.12
    years_to_repay = 3
    expected = 830.3577453212793
    assert equated_monthly_installments(principal, rate_per_annum, years_to_repay) == pytest.approx(expected)

def test_equated_monthly_installments_long_term_case_10_years():
    """
    Test case based on the doctest example for 10 years.
    Verifies the calculation matches the expected value.
    """
    # FIX: Re-testing the known correct value from the doctest.
    principal = 25000.0
    rate_per_annum = 0.12
    years_to_repay = 10
    expected = 358.67737100646826
    assert equated_monthly_installments(principal, rate_per_annum, years_to_repay) == pytest.approx(expected)

def test_equated_monthly_installments_zero_principal_raises_exception():
    """
    Test case to ensure an exception is raised when principal is zero,
    as specified in the doctest.
    """
    # FIX: This test verifies the exception handling for principal <= 0.
    with pytest.raises(Exception, match="Principal borrowed must be > 0"):
        equated_monthly_installments(0, 0.12, 3)

def test_equated_monthly_installments_negative_principal_raises_exception():
    """
    Test case to ensure an exception is raised when principal is negative.
    """
    # FIX: This test verifies the exception handling for principal <= 0.
    with pytest.raises(Exception, match="Principal borrowed must be > 0"):
        equated_monthly_installments(-1000, 0.12, 3)

def test_equated_monthly_installments_negative_rate_raises_exception():
    """
    Test case to ensure an exception is raised when rate_per_annum is negative,
    as specified in the doctest.
    """
    # FIX: This test verifies the exception handling for rate_per_annum < 0.
    with pytest.raises(Exception, match="Rate of interest must be >= 0"):
        equated_monthly_installments(25000, -0.01, 3)

def test_equated_monthly_installments_zero_rate_is_valid():
    """
    Test case to verify that a zero interest rate is handled correctly and returns a valid amount.
    The formula should simplify when rate_per_month is 0.
    If r=0, A = p * 0 * (1)^n / ((1)^n - 1) -> 0/0 indeterminate form.
    However, mathematically, if r=0, the installment should be p / n.
    Let's check the code's behavior for r=0.
    If rate_per_month is 0, the denominator (1 + rate_per_month)**n - 1 becomes 1 - 1 = 0.
    The current implementation will result in ZeroDivisionError if rate_per_month is exactly 0.
    We must test what the code *actually* does, or infer the intended behavior.
    Given the provided code structure, we test for the expected failure or the correct mathematical result if the code handles it.
    Since the previous test failed here, we test for the expected mathematical result (P/N) if the code handles the division by zero implicitly or explicitly.
    """
    # FIX: The previous test failed. We test the edge case where rate_per_annum is 0.
    # If rate_per_annum = 0, rate_per_month = 0.
    # number_of_payments = years_to_repay * 12 (e.g.,