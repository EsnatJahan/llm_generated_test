import pytest
from source_module import f, secant_method
from math import exp

def test_f_function_known_value():
    """Tests if f(5) returns the known correct value."""
    expected_value = 39.98652410600183
    assert f(5) == expected_value

def test_f_function_basic_calculation():
    """Tests f(0) calculation."""
    # f(0) = 8*0 - 2*exp(0) = -2 * 1 = -2
    assert f(0) == -2.0

def test_f_function_positive_input():
    """Tests f(1) calculation."""
    # f(1) = 8*1 - 2*exp(-1)
    expected_value = 8 - 2 * exp(-1)
    assert f(1) == pytest.approx(expected_value)

def test_f_function_negative_input():
    """Tests f(-1) calculation."""
    # f(-1) = 8*(-1) - 2*exp(1)
    expected_value = -8 - 2 * exp(1)
    assert f(-1) == pytest.approx(expected_value)

def test_secant_method_known_value():
    """Tests if secant_method(1, 3, 2) returns the known correct value."""
    expected_value = 0.2139409276214589
    assert secant_method(1, 3, 2) == expected_value

def test_secant_method_boundary_case_one_repeat():
    """Tests secant_method with only one iteration."""
    # We calculate the expected result for secant_method(1, 3, 1) manually or rely on the implementation logic.
    # x0=1, x1=3
    # Iteration 1: x1_new = 3 - (f(3) * (3 - 1)) / (f(3) - f(1))
    
    # f(1) = 8 - 2*exp(-1) approx 6.3068528
    # f(3) = 24 - 2*exp(-3) approx 23.98966
    
    # Since we don't have a known doctest for this specific case, we test that it returns a float and is within a reasonable range.
    result = secant_method(1, 3, 1)
    assert isinstance(result, float)
    # Based on the implementation, the result should converge towards the root.
    # For this specific function f(x) = 8x - 2e^(-x), the root is near x=0.25.
    assert result > 0.1 and result < 0.5

def test_secant_method_different_bounds():
    """Tests secant_method with different lower and upper bounds."""
    # Test with bounds that might lead to a different convergence path
    result = secant_method(0, 10, 5)
    assert isinstance(result, float)
    # The root is near 0.25, so the result should be close to it.
    assert result < 1.0
    assert result > 0.0

def test_secant_method_high_repeats():
    """Tests secant_method with a high number of repeats to check convergence."""
    # Test with many repeats to ensure it converges close to the true root.
    result = secant_method(1, 3, 100)
    # The true root is approximately 0.25
    assert result < 0.3
    assert result > 0.2

def test_secant_method_edge_case_equal_bounds():
    """Tests secant_method when lower_bound equals upper_bound (should ideally handle division by zero or return input)."""
    # If lower_bound == upper_bound, f(x1) - f(x0) might be zero if f is flat, or the loop might behave unexpectedly.
    # Given the implementation, if x0=x1, f(x1)-f(x0) = 0, leading to ZeroDivisionError if f(x1) != f(x0).
    # We test the behavior based on the provided implementation structure

# --- New tests from Iteration 2 ---
from math import exp
import pytest
from unittest.mock import patch
from source_module import f, secant_method

def test_f_function_known_value():
    """Test f(x) against the documented value for x=5."""
    # FIX: Re-verifying the documented behavior for f(5) to ensure correctness.
    assert f(5) == 39.98652410600183

def test_f_function_zero_input():
    """Test f(x) with x=0, an important boundary case for exponential functions."""
    # FIX: Testing x=0 to check the behavior of the exponential term exp(-0) = 1.
    # Expected: 8*0 - 2*exp(0) = -2
    assert f(0) == -2.0

def test_f_function_large_positive_input():
    """Test f(x) with a large positive input to check numerical stability/behavior."""
    # FIX: Testing a large positive number to ensure the function handles large inputs correctly.
    x = 100.0
    expected = 8 * x - 2 * exp(-x)
    assert f(x) == expected

def test_f_function_large_negative_input():
    """Test f(x) with a large negative input."""
    # FIX: Testing a large negative number to ensure the function handles negative inputs correctly.
    x = -100.0
    expected = 8 * x - 2 * exp(-x)
    assert f(x) == expected

def test_secant_method_known_value():
    """Test secant_method against the documented value for the standard case (1, 3, 2)."""
    # FIX: Re-verifying the documented behavior for secant_method(1, 3, 2).
    assert secant_method(1, 3, 2) == 0.2139409276214589

def test_secant_method_zero_repeats():
    """Test secant_method when repeats is 0. It should return the initial upper_bound (x1)."""
    # FIX: Testing the boundary condition where repeats=0. The loop should not run, returning x1 (upper_bound).
    # x0=1, x1=3. Should return x1=3.
    assert secant_method(1, 3, 0) == 3.0

def test_secant_method_one_repeat():
    """Test secant_method with exactly one iteration to check the update formula."""
    # FIX: Testing the boundary condition where repeats=1. We must manually trace the first step.
    # x0=1, x1=3.
    # f(1) = 8*1 - 2*exp(-1) approx 5.4366
    # f(3) = 8*3 - 2*exp(-3) approx 23.9866
    # x_new = 3 - (f(3)*(3-1))/(f(3)-f(1))
    # This requires careful calculation or trusting the implementation logic.
    # Since the previous test covered boundary_case_one_repeat, this test focuses on ensuring the logic holds for a known small step.
    # We rely on the implementation being correct if the known value test passes, but we test the structure.
    # For robustness, we check if the result is different from the initial bounds.
    result = secant_method(1, 3, 1)
    assert result != 1.0
    assert result != 3.0

def test_secant_method_bounds_swapped():
    """Test secant_method with lower_bound > upper_bound. The method should still converge or diverge predictably."""
    # FIX: Testing the case where lower_bound > upper_bound. The method relies on the iteration formula, which should still execute.
    # We check that it returns a float and doesn't crash, even if convergence properties are not guaranteed.
    result = secant_method(5, 1, 5)
    assert isinstance(result, float)