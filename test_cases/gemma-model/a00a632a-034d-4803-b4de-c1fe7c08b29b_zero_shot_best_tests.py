from scipy.constants import g
import pytest
from source_module import period_of_pendulum
from math import isclose

def test_period_of_pendulum_known_values_1():
    """Test period_of_pendulum with known values from documentation."""
    expected_1 = 2.2252155506257845
    actual_1 = period_of_pendulum(1.23)
    assert isclose(actual_1, expected_1)

def test_period_of_pendulum_known_values_2():
    """Test period_of_pendulum with another known value."""
    expected_2 = 3.0888278441908574
    actual_2 = period_of_pendulum(2.37)
    assert isclose(actual_2, expected_2)

def test_period_of_pendulum_known_values_3():
    """Test period_of_pendulum with a third known value."""
    expected_3 = 4.76073193364765
    actual_3 = period_of_pendulum(5.63)
    assert isclose(actual_3, expected_3)

def test_period_of_pendulum_zero_length():
    """Test the edge case where the length is zero."""
    expected = 0.0
    actual = period_of_pendulum(0)
    assert actual == expected

def test_period_of_pendulum_negative_length_raises_value_error():
    """Test that a negative length raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        period_of_pendulum(-12)
    assert "The length should be non-negative" in str(excinfo.value)

def test_period_of_pendulum_small_positive_length():
    """Test period calculation for a small positive length."""
    # Test a value not explicitly listed but positive
    length = 1.0
    # Expected calculation: 2 * pi * (1.0 / g)**0.5
    expected = 2 * pytest.approx(3.141592653589793) * (1.0 / 9.8)**0.5
    actual = period_of_pendulum(length)
    assert isclose(actual, expected)

def test_period_of_pendulum_larger_positive_length():
    """Test period calculation for a larger positive length."""
    length = 10.0
    # Expected calculation: 2 * pi * (10.0 / g)**0.5
    expected = 2 * pytest.approx(3.141592653589793) * (10.0 / 9.8)**0.5
    actual = period_of_pendulum(length)
    assert isclose(actual, expected)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import period_of_pendulum
from math import pi
from scipy.constants import g

# FIX: Test case derived from the doctest for length = 1.23 to ensure precision is met.
def test_period_of_pendulum_known_value_1():
    """Tests period_of_pendulum with the value 1.23, matching the doctest."""
    expected = 2.2252155506257845
    assert period_of_pendulum(1.23) == pytest.approx(expected)

# FIX: Test case derived from the doctest for length = 2.37 to ensure precision is met.
def test_period_of_pendulum_known_value_2():
    """Tests period_of_pendulum with the value 2.37, matching the doctest."""
    expected = 3.0888278441908574
    assert period_of_pendulum(2.37) == pytest.approx(expected)

# FIX: Test case derived from the doctest for length = 5.63 to ensure precision is met.
def test_period_of_pendulum_known_value_3():
    """Tests period_of_pendulum with the value 5.63, matching the doctest."""
    expected = 4.76073193364765
    assert period_of_pendulum(5.63) == pytest.approx(expected)

# FIX: Test case derived from the doctest for length = 0 to ensure zero handling is correct.
def test_period_of_pendulum_zero_length():
    """Tests period_of_pendulum with length 0, which should return 0.0."""
    assert period_of_pendulum(0) == 0.0

# FIX: Test case derived from the doctest for negative length to ensure ValueError is raised.
def test_period_of_pendulum_negative_length_raises_value_error():
    """Tests that a negative length raises a ValueError as specified in the doctest."""
    with pytest.raises(ValueError, match="The length should be non-negative"):
        period_of_pendulum(-12)

# FIX: Test case for a very small positive length (boundary condition near zero).
def test_period_of_pendulum_very_small_positive_length():
    """Tests period_of_pendulum with a very small positive length to check calculation stability."""
    # Since T = 2 * pi * sqrt(L/g), for L -> 0, T -> 0.
    small_length = 1e-9
    expected = 2 * pi * (small_length / g) ** 0.5
    assert period_of_pendulum(small_length) == pytest.approx(expected)

# FIX: Test case for a very large positive length (boundary condition for large inputs).
def test_period_of_pendulum_very_large_positive_length():
    """Tests period_of_pendulum with a very large positive length."""
    large_length = 1e6
    expected = 2 * pi * (large_length / g) ** 0.5
    assert period_of_pendulum(large_length) == pytest.approx(expected)