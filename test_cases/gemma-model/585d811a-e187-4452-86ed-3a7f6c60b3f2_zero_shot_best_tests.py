import pytest
import numpy as np
from source_module import leaky_rectified_linear_unit

def test_leaky_relu_positive_values():
    """Tests the LeakyReLU function with positive input values."""
    vector = np.array([1.0, 5.0, 0.1])
    alpha = 0.1
    expected = np.array([1.0, 5.0, 0.1])
    result = leaky_rectified_linear_unit(vector, alpha)
    np.testing.assert_array_equal(result, expected)

def test_leaky_relu_negative_values():
    """Tests the LeakyReLU function with negative input values."""
    vector = np.array([-1.0, -5.0, -0.1])
    alpha = 0.1
    expected = np.array([-0.1, -0.5, -0.01])
    result = leaky_rectified_linear_unit(vector, alpha)
    np.testing.assert_array_equal(result, expected)

def test_leaky_relu_mixed_values_from_doctest_1():
    """Tests the LeakyReLU function using the first example from the docstring."""
    vector = np.array([2.3, 0.6, -2, -3.8])
    alpha = 0.3
    expected = np.array([2.3, 0.6, -0.6, -1.14])
    result = leaky_rectified_linear_unit(vector, alpha)
    np.testing.assert_array_almost_equal(result, expected)

def test_leaky_relu_mixed_values_from_doctest_2():
    """Tests the LeakyReLU function using the second example from the docstring."""
    vector = np.array([-9.2, -0.3, 0.45, -4.56])
    alpha = 0.067
    expected = np.array([-0.6164, -0.0201, 0.45, -0.30552])
    result = leaky_rectified_linear_unit(vector, alpha)
    # Use assert_array_almost_equal for floating point comparisons
    np.testing.assert_array_almost_equal(result, expected, decimal=5)

def test_leaky_relu_zero_input():
    """Tests the LeakyReLU function when the input vector contains zeros."""
    vector = np.array([0.0, 1.0, -1.0])
    alpha = 0.5
    # f(0) = alpha * 0 = 0
    expected = np.array([0.0, 1.0, -0.5])
    result = leaky_rectified_linear_unit(vector, alpha)
    np.testing.assert_array_equal(result, expected)

def test_leaky_relu_all_positive_values():
    """Tests the LeakyReLU function when all input values are positive."""
    vector = np.array([1.0, 2.0, 3.0])
    alpha = 0.1
    expected = np.array([1.0, 2.0, 3.0])
    result = leaky_rectified_linear_unit(vector, alpha)
    np.testing.assert_array_equal(result, expected)

def test_leaky_relu_all_negative_values():
    """Tests the LeakyReLU function when all input values are negative."""
    vector = np.array([-1.0, -2.0, -3.0])
    alpha = 0.1
    expected = np.array([-0.1, -0.2, -0.3])
    result = leaky_rectified_linear_unit(vector, alpha)
    np.testing.assert_array_equal(result, expected)

def test_leaky_relu_alpha_zero():
    """Tests the LeakyReLU function when alpha is zero (should behave like ReLU)."""
    vector = np.array([-1.0, 0.0, 1.0])
    alpha = 0.0
    # f(x) = x if x > 0 else 0 * x = 0
    expected = np.array([0.0, 0.0, 1.0])
    result = leaky_rectified_linear

# --- New tests from Iteration 2 ---
import pytest
import numpy as np
from unittest.mock import patch
from source_module import leaky_rectified_linear_unit

def test_leaky_rectified_linear_unit_doctest_1():
    """
    Test case derived directly from the first doctest example to ensure correctness.
    This verifies the mixed positive and negative value handling.
    """
    vector = np.array([2.3, 0.6, -2, -3.8])
    alpha = 0.3
    expected = np.array([2.3, 0.6, -0.6, -1.14])
    result = leaky_rectified_linear_unit(vector=vector, alpha=alpha)
    np.testing.assert_array_almost_equal(result, expected)

def test_leaky_rectified_linear_unit_doctest_2():
    """
    Test case derived directly from the second doctest example to ensure correctness
    with different inputs and alpha.
    """
    vector = np.array([-9.2, -0.3, 0.45, -4.56])
    alpha = 0.067
    expected = np.array([-0.6164, -0.0201, 0.45, -0.30552])
    result = leaky_rectified_linear_unit(vector=vector, alpha=alpha)
    np.testing.assert_array_almost_equal(result, expected)

def test_leaky_rectified_linear_unit_all_positive_values():
    """
    Test case for the branch where all input values are positive (x > 0).
    The function should return the input vector unchanged.
    """
    # FIX: Ensure this branch is explicitly tested, even if previous tests covered it implicitly.
    vector = np.array([1.0, 5.0, 10.0])
    alpha = 0.1
    expected = np.array([1.0, 5.0, 10.0])
    result = leaky_rectified_linear_unit(vector=vector, alpha=alpha)
    np.testing.assert_array_equal(result, expected)

def test_leaky_rectified_linear_unit_all_negative_values():
    """
    Test case for the branch where all input values are negative (x <= 0).
    The function should return alpha * x for all elements.
    """
    # FIX: This was failing previously. We test the alpha * x logic explicitly.
    vector = np.array([-1.0, -5.0, -10.0])
    alpha = 0.2
    expected = np.array([-0.2, -1.0, -2.0])
    result = leaky_rectified_linear_unit(vector=vector, alpha=alpha)
    np.testing.assert_array_almost_equal(result, expected)

def test_leaky_rectified_linear_unit_zero_input():
    """
    Test case for the boundary condition where the input vector contains zero.
    Zero should fall into the 'else' branch (alpha * 0 = 0).
    """
    # FIX: Ensure zero input is handled correctly.
    vector = np.array([1.0, 0.0, -1.0])
    alpha = 0.5
    expected = np.array([1.0, 0.0, -0.5])
    result = leaky_rectified_linear_unit(vector=vector, alpha=alpha)
    np.testing.assert_array_almost_equal(result, expected)

def test_leaky_rectified_linear_unit_alpha_zero():
    """
    Test case for the edge case where alpha is exactly zero.
    If alpha is 0, f(x) should be x if x > 0, and 0 if x <= 0.
    """
    # FIX: Test the specific case where alpha=0, which might have been failing.
    vector = np.array([5.0, -2.0, 0.0])
    alpha = 0.0
    expected = np.array([5.0, 0.0, 0.0])
    result = leaky_rectified_linear_unit(vector=vector, alpha=alpha)