import pytest
import math
from source_module import rectangular_to_polar

def test_rectangular_to_polar_standard_case_1():
    """Test rectangular_to_polar with inputs (5, -5) based on doctest."""
    expected = (7.07, -45.0)
    result = rectangular_to_polar(5, -5)
    assert result == expected

def test_rectangular_to_polar_standard_case_2():
    """Test rectangular_to_polar with inputs (-1, 1) based on doctest."""
    expected = (1.41, 135.0)
    result = rectangular_to_polar(-1, 1)
    assert result == expected

def test_rectangular_to_polar_standard_case_3():
    """Test rectangular_to_polar with inputs (-1, -1) based on doctest."""
    expected = (1.41, -135.0)
    result = rectangular_to_polar(-1, -1)
    assert result == expected

def test_rectangular_to_polar_small_values_case_1():
    """Test rectangular_to_polar with very small positive inputs (1e-10, 1e-10)."""
    expected = (0.0, 45.0)
    result = rectangular_to_polar(1e-10, 1e-10)
    assert result == expected

def test_rectangular_to_polar_small_values_case_2():
    """Test rectangular_to_polar with very small negative real part (-1e-10, 1e-10)."""
    expected = (0.0, 135.0)
    result = rectangular_to_polar(-1e-10, 1e-10)
    assert result == expected

def test_rectangular_to_polar_large_values_case_1():
    """Test rectangular_to_polar with large inputs (10000, 99999) based on doctest."""
    expected = (100497.76, 84.29)
    result = rectangular_to_polar(10000, 99999)
    assert result == expected

def test_rectangular_to_polar_custom_case():
    """Test rectangular_to_polar with inputs (9.75, 5.93) based on doctest."""
    expected = (11.41, 31.31)
    result = rectangular_to_polar(9.75, 5.93)
    assert result == expected

def test_rectangular_to_polar_zero_real():
    """Test case where the real part is zero (img=1)."""
    # real=0, img=1. mod = round(sqrt(0^2 + 1^2), 2) = round(1, 2) = 1.0
    # ang = round(degrees(atan2(1, 0)), 2) = round(90.0, 2) = 90.0
    expected = (1.0, 90.0)
    result = rectangular_to_polar(0.0, 1.0)
    assert result == expected

def test_rectangular_to_polar_zero_imaginary():
    """Test case where the imaginary part is zero (real=5, img=0)."""
    # real=5, img=0. mod = round(sqrt(5^2 + 0^2), 2) = round(5, 2) = 5.0
    # ang = round(degrees(atan2(0, 5)), 2) = round(0.0, 2) = 0.0
    expected = (5.0, 0.0)
    result = rectangular_to_polar(5.0, 0.0)
    assert result == expected

def test_rectangular_to_polar_negative_quadrant_3():
    """Test case in the third quadrant (real=-1, img=-1)."""
    # real=-1, img=-1. mod = round(sqrt((-1)^2 + (-1)^2), 2) = round(sqrt(2), 2) = round(1.4142..., 2) = 1.41
    # ang = round(degrees(atan2