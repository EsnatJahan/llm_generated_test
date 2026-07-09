import pytest
from source_module import res
import math

def test_res_positive_base_and_exponent():
    """Tests the case where both x and y are positive, relying on the log10 formula."""
    # Based on doctest: res(5, 7) == 4.892790030352132
    expected_value = 4.892790030352132
    actual_value = res(5, 7)
    assert actual_value == expected_value

def test_res_zero_base():
    """Tests the case where the base x is 0, which should return 0."""
    # Based on doctest: res(0, 5) == 0
    assert res(0, 5) == 0

def test_res_zero_exponent():
    """Tests the case where the exponent y is 0, which should return 1."""
    # Based on doctest: res(3, 0) == 1
    assert res(3, 0) == 1

def test_res_negative_base_raises_assertion_error():
    """Tests that providing a negative base x raises an AssertionError as per doctest."""
    with pytest.raises(AssertionError) as excinfo:
        res(-1, 5)
    assert "This should never happen" in str(excinfo.value)

def test_res_negative_exponent_with_positive_base():
    """
    Tests the case where x is positive and y is negative.
    The code uses y * math.log10(x).
    Test case: res(10, -1) should be -1 * log10(10) = -1 * 1 = -1.0
    """
    expected_value = -1.0
    actual_value = res(10, -1)
    assert actual_value == expected_value

def test_res_large_numbers():
    """Tests the function with larger positive inputs."""
    # Test case: res(100, 2) should be 2 * log10(100) = 2 * 2 = 4.0
    expected_value = 4.0
    actual_value = res(100, 2)
    assert actual_value == expected_value

def test_res_non_integer_inputs():
    """Tests the function with floating-point inputs."""
    # Test case: res(10.0, 2) should be 2 * log10(10.0) = 2 * 1 = 2.0
    expected_value = 2.0
    actual_value = res(10.0, 2)
    assert actual_value == expected_value

def test_res_non_integer_base_and_exponent():
    """Tests the function with floating-point inputs for x and y."""
    # Test case: res(10.0, 0.5) should be 0.5 * log10(10.0) = 0.5 * 1 = 0.5
    expected_value = 0.5
    actual_value = res(10.0, 0.5)
    assert actual_value == expected_value

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import res
import math

def test_res_positive_base_and_exponent_doc_truth():
    """
    Test case derived from doctest: res(5, 7) should return 4.892790030352132.
    This covers the main branch where 0 is not in (x, y).
    """
    expected = 4.892790030352132
    assert res(5, 7) == expected

def test_res_zero_base_branch():
    """
    Test case derived from doctest: res(0, 5) should return 0.
    This covers the elif x == 0: branch.
    """
    assert res(0, 5) == 0

def test_res_zero_exponent_branch():
    """
    Test case derived from doctest: res(3, 0) should return 1.
    This covers the elif y == 0: branch.
    """
    assert res(3, 0) == 1

def test_res_negative_base_raises_assertion_error():
    """
    Test case to verify that providing a negative base (x) raises AssertionError,
    as implied by the doctest for res(-1, 5).
    This tests the final raise AssertionError.
    """
    with pytest.raises(AssertionError, match="This should never happen"):
        res(-1, 5)

def test_res_negative_exponent_with_positive_base():
    """
    Test case to verify behavior when the exponent (y) is negative but the base (x) is positive.
    This should fall into the first branch: return y * math.log10(x).
    """
    # Test res(10, -1) -> -1 * log10(10) = -1 * 1 = -1.0
    assert res(10, -1) == -1.0

def test_res_negative_base_and_negative_exponent():
    """
    Test case to verify behavior when both inputs are negative.
    Since 0 is not in (-2, -3), it should calculate y * log10(x).
    res(-2, -3) -> -3 * log10(-2) -> This will raise ValueError from math.log10.
    However, based on the existing code structure, if 0 is not present, it executes the formula.
    We must test what happens when math.log10 is called with a negative number.
    """
    with pytest.raises(ValueError):
        res(-2, -3)

def test_res_non_integer_inputs_with_positive_base():
    """
    Test case to verify behavior when inputs are floats, ensuring the formula path is taken.
    res(10.0, 2.0) -> 2.0 * log10(10.0) = 2.0 * 1.0 = 2.0
    """
    assert res(10.0, 2.0) == 2.0

def test_res_non_integer_base_and_exponent_zero_check():
    """
    Test case to ensure that if one input is zero (e.g., x=0.0), it correctly hits the x==0 branch.
    res(0.0, 5) should return 0.
    """
    assert res(0.0, 5) == 0

def test_res_non_integer_inputs_with_zero_exponent():
    """
    Test case to ensure that if the exponent is zero (e.g., y=0.0), it correctly hits the y==0 branch.
    res(100.0, 0.0) should return 1.
    """
    assert res(100.0, 0.0) == 1

def test_res_large_numbers_with_negative_exponent():
    """
    Test case to ensure the formula works correctly with large positive bases and negative exponents.
    res(1000, -2) -> -2 * log10(1000) = -2 * 3 = -6.0
    """
    assert res(1000, -2) == -6.0