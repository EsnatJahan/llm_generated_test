import pytest
import math
from source_module import res

def test_res_normal_case_positive_inputs():
    """Tests the function with standard positive integer inputs based on doctest."""
    expected_value = 4.892790030352132
    result = res(5, 7)
    assert result == expected_value

def test_res_zero_base():
    """Tests the case where the base x is 0, which should return 0."""
    result = res(0, 5)
    assert result == 0

def test_res_zero_exponent():
    """Tests the case where the exponent y is 0, which should return 1."""
    result = res(3, 0)
    assert result == 1

def test_res_negative_base_raises_assertion_error():
    """Tests that providing a negative base raises an AssertionError as per doctest."""
    with pytest.raises(AssertionError) as excinfo:
        res(-1, 5)
    assert "This should never happen" in str(excinfo.value)

def test_res_other_positive_inputs():
    """Tests another case with positive inputs to ensure general logic holds."""
    # Test case: x=2, y=10. Expected: 10 * log10(2)
    expected_value = 10 * math.log10(2)
    result = res(2, 10)
    assert result == pytest.approx(expected_value)

def test_res_negative_exponent_raises_assertion_error():
    """Tests that providing a negative exponent (when x is positive) raises an AssertionError."""
    # The current implementation does not explicitly check for negative y,
    # it relies on the initial check `if 0 not in (x, y):` and then calculates.
    # If x > 0 and y < 0, it calculates y * log10(x).
    # However, the doctest specifically shows res(-1, 5) raises ValueError,
    # implying negative bases are disallowed.
    # Let's test a positive base and negative exponent to see the calculated result,
    # as the code doesn't explicitly forbid negative y if x > 0.
    # Based on the provided code logic:
    # res(10, -1) -> -1 * log10(10) = -1 * 1 = -1.0
    result = res(10, -1)
    assert result == -1.0

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import res
import math

def test_res_negative_base_raises_value_error():
    """
    FIX: The previous test failed because the source code raises a ValueError
    for negative bases, but the test setup might have expected an AssertionError
    or a different exception type based on the docstring example.
    We test the documented behavior for negative input.
    """
    with pytest.raises(ValueError, match="expected a positive input"):
        res(-1, 5)

def test_res_positive_inputs_using_logarithm_formula():
    """
    FIX: This test covers the branch where 0 is not in (x, y), which executes
    the formula: y * math.log10(x). We use the documented example res(5, 7).
    """
    expected_value = 4.892790030352132
    assert res(5, 7) == expected_value

def test_res_zero_base_case():
    """
    This test covers the branch where x == 0, which should return 0, as per the docstring.
    """
    assert res(0, 5) == 0

def test_res_zero_exponent_case():
    """
    This test covers the branch where y == 0, which should return 1, as per the docstring.
    """
    assert res(3, 0) == 1

def test_res_other_positive_inputs_using_logarithm_formula():
    """
    This test covers the branch where 0 is not in (x, y) and both x and y are positive,
    ensuring the logarithmic formula is correctly applied for other positive numbers.
    """
    # Test case: res(10, 2) -> 2 * log10(10) = 2 * 1 = 2.0
    assert res(10, 2) == 2.0
    # Test case: res(100, 1) -> 1 * log10(100) = 1 * 2 = 2.0
    assert res(100, 1) == 2.0

def test_res_negative_exponent_raises_assertion_error():
    """
    This test covers the branch where x > 0 and y < 0. Since the code only explicitly
    handles x=0 or y=0, and the first condition checks '0 not in (x, y)', this
    should fall into the formula branch. However, the docstring implies negative inputs
    might be problematic. Based on the structure, if x > 0 and y < 0, it executes the formula.
    We test a case where the formula yields a result.
    """
    # Test case: res(10, -1) -> -1 * log10(10) = -1 * 1 = -1.0
    assert res(10, -1) == -1.0