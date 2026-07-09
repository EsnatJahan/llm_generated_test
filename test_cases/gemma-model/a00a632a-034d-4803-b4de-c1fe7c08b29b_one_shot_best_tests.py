import pytest
from source_module import period_of_pendulum
from math import pi
from scipy.constants import g

def test_period_of_pendulum_known_values():
    """Test period_of_pendulum with values provided in the documentation."""
    # Test case 1: L = 1.23
    expected_1 = 2.2252155506257845
    assert period_of_pendulum(1.23) == pytest.approx(expected_1)

    # Test case 2: L = 2.37
    expected_2 = 3.0888278441908574
    assert period_of_pendulum(2.37) == pytest.approx(expected_2)

    # Test case 3: L = 5.63
    expected_3 = 4.76073193364765
    assert period_of_pendulum(5.63) == pytest.approx(expected_3)

def test_period_of_pendulum_zero_length():
    """Test the boundary condition where length is zero."""
    assert period_of_pendulum(0) == 0.0

def test_period_of_pendulum_negative_length_raises_value_error():
    """Test that a negative length raises a ValueError."""
    with pytest.raises(ValueError) as excinfo:
        period_of_pendulum(-12)
    assert "The length should be non-negative" in str(excinfo.value)

def test_period_of_pendulum_small_positive_length():
    """Test with a small positive length to ensure calculation works."""
    length = 0.1
    expected = 2 * pi * (length / g) ** 0.5
    assert period_of_pendulum(length) == pytest.approx(expected)

def test_period_of_pendulum_large_length():
    """Test with a large positive length."""
    length = 1000.0
    expected = 2 * pi * (length / g) ** 0.5
    assert period_of_pendulum(length) == pytest.approx(expected)