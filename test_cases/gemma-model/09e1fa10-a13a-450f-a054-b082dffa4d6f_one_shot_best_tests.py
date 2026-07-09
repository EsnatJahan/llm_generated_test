import pytest
from source_module import actual_power, power


def test_actual_power_base_case():
    """Tests actual_power with a standard base and exponent."""
    assert actual_power(3, 2) == 9

def test_actual_power_larger_numbers():
    """Tests actual_power with larger inputs based on doctests."""
    assert actual_power(5, 3) == 125
    assert actual_power(2, 5) == 32

def test_actual_power_exponent_zero():
    """Tests actual_power when the exponent b is 0 (a^0 = 1)."""
    assert actual_power(7, 0) == 1

def test_actual_power_base_one():
    """Tests actual_power when the base a is 1."""
    assert actual_power(1, 10) == 1

def test_actual_power_base_zero():
    """Tests actual_power when the base a is 0 (0^b)."""
    assert actual_power(0, 5) == 0
    assert actual_power(0, 0) == 1  # Based on b=0 case

def test_actual_power_negative_base_even_exponent():
    """Tests actual_power with a negative base and an even exponent."""
    # (-2)^2 = 4
    assert actual_power(-2, 2) == 4
    # (-3)^4 = 81
    assert actual_power(-3, 4) == 81

def test_actual_power_negative_base_odd_exponent():
    """Tests actual_power with a negative base and an odd exponent."""
    # (-2)^3 = -8
    assert actual_power(-2, 3) == -8
    # (-3)^3 = -27
    assert actual_power(-3, 3) == -27

def test_actual_power_large_exponent():
    """Tests actual_power with a larger exponent to check divide and conquer."""
    # 2^10 = 1024
    assert actual_power(2, 10) == 1024

def test_actual_power_large_base_small_exponent():
    """Tests actual_power with a larger base and small exponent."""
    # 10^3 = 1000
    assert actual_power(10, 3) == 1000


def test_power_positive_exponent():
    """Tests power function with a positive exponent (a^b)."""
    # power(4, 6) == 4096
    assert power(4, 6) == 4096
    # power(2, 3) == 8
    assert power(2, 3) == 8

def test_power_negative_base_positive_exponent():
    """Tests power function with a negative base and a positive exponent."""
    # power(-2, 3) should be 1 / actual_power(-2, -3) = 1 / (1/8) = -8. Wait, check logic.
    # power(-2, 3) = actual_power(-2, 3) = -8
    assert power(-2, 3) == -8

def test_power_positive_base_negative_exponent():
    """Tests power function with a positive base and a negative exponent (1/a^|b|)."""
    # power(2, -3) should be 1 / actual_power(2, 3) = 1 / 8 = 0.125
    assert power(2, -3) == 0.125

def test_power_negative_base_negative_exponent():
    """Tests power function with a negative base and a negative exponent (1/|a|^|b|)."""
    # power(-2, -3) should be 1 / actual_power(-2, 3) = 1 / (-8) = -0.125
    assert power(-2, -3) == -0.125

def test_power_base_one():
    """Tests power function when the base a is 1."""
    assert power(1, 100) == 1.0
    assert power(1, -50) == 1.0