import pytest
import math
from source_module import rectangular_to_polar

def test_rectangular_to_polar_doc_test_1():
    """Tests the first example provided in the docstring."""
    # rectangular_to_polar(5,-5) -> (7.07, -45.0)
    expected = (7.07, -45.0)
    result = rectangular_to_polar(5, -5)
    assert result == expected

def test_rectangular_to_polar_doc_test_2():
    """Tests the second example provided in the docstring."""
    # rectangular_to_polar(-1,1) -> (1.41, 135.0)
    expected = (1.41, 135.0)
    result = rectangular_to_polar(-1, 1)
    assert result == expected

def test_rectangular_to_polar_doc_test_3():
    """Tests the third example provided in the docstring."""
    # rectangular_to_polar(-1,-1) -> (1.41, -135.0)
    expected = (1.41, -135.0)
    result = rectangular_to_polar(-1, -1)
    assert result == expected

def test_rectangular_to_polar_doc_test_4():
    """Tests the fourth example provided in the docstring (small values)."""
    # rectangular_to_polar(1e-10,1e-10) -> (0.0, 45.0)
    expected = (0.0, 45.0)
    result = rectangular_to_polar(1e-10, 1e-10)
    assert result == expected

def test_rectangular_to_polar_doc_test_5():
    """Tests the fifth example provided in the docstring (small negative real part)."""
    # rectangular_to_polar(-1e-10,1e-10) -> (0.0, 135.0)
    expected = (0.0, 135.0)
    result = rectangular_to_polar(-1e-10, 1e-10)
    assert result == expected

def test_rectangular_to_polar_doc_test_6():
    """Tests the sixth example provided in the docstring (larger values)."""
    # rectangular_to_polar(9.75,5.93) -> (11.41, 31.31)
    expected = (11.41, 31.31)
    result = rectangular_to_polar(9.75, 5.93)
    assert result == expected

def test_rectangular_to_polar_doc_test_7():
    """Tests the seventh example provided in the docstring (large values)."""
    # rectangular_to_polar(10000,99999) -> (100497.76, 84.29)
    expected = (100497.76, 84.29)
    result = rectangular_to_polar(10000, 99999)
    assert result == expected

def test_rectangular_to_polar_zero_real():
    """Tests case where the real part is zero (purely imaginary input)."""
    # Test case: real=0, img=1
    # mod = round(sqrt(0^2 + 1^2), 2) = round(1, 2) = 1.0
    # ang = round(degrees(atan2(1, 0)), 2) = round(90.0, 2) = 90.0
    expected = (1.0, 90.0)
    result = rectangular_to_polar(0.0, 1.0)
    assert result == expected

def test_rectangular_to_polar_zero_imaginary():
    """Tests case where the imaginary part is zero (purely real input, positive)."""
    # Test case: real=5, img=0
    # mod = round(sqrt(5^2 + 0^2), 2) = round(5, 2) = 5.0
    # ang = round(degrees(atan2(0, 5)), 2) = round(0.0,