from math import floor
import pytest
from fractions import Fraction
from source_module import continued_fraction

def test_continued_fraction_integer():
    """Test continued_fraction for an integer represented as a Fraction."""
    # Known correct value: continued_fraction(Fraction(2)) -> [2]
    result = continued_fraction(Fraction(2))
    assert result == [2]

def test_continued_fraction_complex_decimal_string():
    """Test continued_fraction for a decimal number provided as a string."""
    # Known correct value: continued_fraction(Fraction("3.245")) -> [3, 4, 12, 4]
    result = continued_fraction(Fraction("3.245"))
    assert result == [3, 4, 12, 4]

def test_continued_fraction_simple_decimal():
    """Test continued_fraction for a simple decimal number."""
    # Known correct value: continued_fraction(Fraction("2.25")) -> [2, 4]
    result = continued_fraction(Fraction("2.25"))
    assert result == [2, 4]

def test_continued_fraction_reciprocal():
    """Test continued_fraction for the reciprocal of a decimal number."""
    # Known correct value: continued_fraction(1/Fraction("2.25")) -> [0, 2, 4]
    result = continued_fraction(1/Fraction("2.25"))
    assert result == [0, 2, 4]

def test_continued_fraction_fraction_string():
    """Test continued_fraction for a fraction provided as a string representation."""
    # Known correct value: continued_fraction(Fraction("415/93")) -> [4, 2, 6, 7]
    result = continued_fraction(Fraction("415/93"))
    assert result == [4, 2, 6, 7]

def test_continued_fraction_zero():
    """Test continued_fraction for zero."""
    # Known correct value: continued_fraction(Fraction(0)) -> [0]
    result = continued_fraction(Fraction(0))
    assert result == [0]

def test_continued_fraction_simple_fraction():
    """Test continued_fraction for a simple fraction like 0.75."""
    # Known correct value: continued_fraction(Fraction(0.75)) -> [0, 1, 3]
    result = continued_fraction(Fraction(0.75))
    assert result == [0, 1, 3]

def test_continued_fraction_negative_decimal():
    """Test continued_fraction for a negative decimal number."""
    # Known correct value: continued_fraction(Fraction("-2.25")) -> [-3, 1, 3]
    result = continued_fraction(Fraction("-2.25"))
    assert result == [-3, 1, 3]

def test_continued_fraction_negative_fraction():
    """Test continued_fraction for a negative fraction."""
    # Test case derived from logic: -1/2 = -0.5. Should be [-1, 2] if we follow the pattern for negative numbers.
    # -0.5 = floor(-0.5) = -1. Remainder = -0.5 - (-1) = 0.5. Next fraction is 1/0.5 = 2. Result: [-1, 2]
    result = continued_fraction(Fraction(-1, 2))
    assert result == [-1, 2]

def test_continued_fraction_fraction_with_large_numbers():
    """Test continued_fraction with a fraction that results in larger intermediate steps."""
    # Test case: 10/3 = 3 + 1/3. Should be [3, 3]
    result = continued_fraction(Fraction(10, 3))
    assert result == [3, 3]