import pytest
from source_module import actual_power, power

def test_actual_power_base_case_b_is_zero():
    """Test actual_power when the exponent b is 0, which should return 1."""
    assert actual_power(5, 0) == 1

def test_actual_power_example_3_to_2():
    """Test actual_power(3, 2) based on doctest example."""
    assert actual_power(3, 2) == 9

def test_actual_power_example_5_to_3():
    """Test actual_power(5, 3) based on doctest example."""
    assert actual_power(5, 3) == 125

def test_actual_power_example_2_to_5():
    """Test actual_power(2, 5) based on doctest example."""
    assert actual_power(2, 5) == 32

def test_actual_power_large_exponent():
    """Test actual_power with a larger exponent to check divide and conquer logic."""
    # 2^10 = 1024
    assert actual_power(2, 10) == 1024

def test_actual_power_even_exponent():
    """Test actual_power with an even exponent (e.g., 3^4 = 81)."""
    assert actual_power(3, 4) == 81

def test_actual_power_odd_exponent():
    """Test actual_power with an odd exponent (e.g., 3^3 = 27)."""
    assert actual_power(3, 3) == 27

def test_actual_power_base_one():
    """Test actual_power when the base a is 1."""
    assert actual_power(1, 100) == 1

def test_actual_power_base_zero_positive_exponent():
    """Test actual_power when the base a is 0 and exponent b is positive."""
    assert actual_power(0, 5) == 0

def test_actual_power_negative_base_even_exponent():
    """Test actual_power with a negative base and an even exponent (e.g., -2^4 = 16)."""
    assert actual_power(-2, 4) == 16

def test_actual_power_negative_base_odd_exponent():
    """Test actual_power with a negative base and an odd exponent (e.g., -2^3 = -8)."""
    assert actual_power(-2, 3) == -8

def test_actual_power_negative_base_zero_exponent():
    """Test actual_power with a negative base and exponent 0."""
    assert actual_power(-5, 0) == 1

def test_actual_power_large_numbers():
    """Test actual_power with moderately large numbers."""
    # 4^3 = 64
    assert actual_power(4, 3) == 64
    # 10^2 = 100
    assert actual_power(10, 2) == 100

def test_power_positive_exponent():
    """Test power function with positive integer exponents."""
    # power(4, 6) -> 4096
    assert power(4, 6) == 4096
    # power(2, 3) -> 8
    assert power(2, 3) == 8
    # power(10, 1) -> 10.0
    assert power(10, 1) == 10.0

def test_power_negative_exponent_positive_base():
    """Test power function with a negative exponent and a positive base."""
    # power(2, -3) -> 1 / (2^3) = 1/8 = 0.125
    assert power(2, -3) == 0.125
    # power(1, -5) -> 1 / (1^5) = 1.0
    assert power(1, -5) == 1.0

def test_power_negative_exponent_negative_base():
    """Test power function with a negative exponent and a negative base."""
    # power(-2, -3) -> 1 / ((-2)^3) = 1 / (-8