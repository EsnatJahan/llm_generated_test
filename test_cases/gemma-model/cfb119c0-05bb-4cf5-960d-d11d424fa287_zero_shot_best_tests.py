from math import floor
import pytest
from fractions import Fraction
from source_module import continued_fraction

def test_continued_fraction_positive_integer():
    """Test continued_fraction for a positive integer (Fraction(2))."""
    result = continued_fraction(Fraction(2))
    assert result == [2]

def test_continued_fraction_complex_decimal_string():
    """Test continued_fraction for a decimal number provided as a string (Fraction("3.245"))."""
    # Expected: [3, 4, 12, 4]
    result = continued_fraction(Fraction("3.245"))
    assert result == [3, 4, 12, 4]

def test_continued_fraction_simple_decimal():
    """Test continued_fraction for a simple decimal number (Fraction("2.25"))."""
    # Expected: [2, 4]
    result = continued_fraction(Fraction("2.25"))
    assert result == [2, 4]

def test_continued_fraction_reciprocal_of_decimal():
    """Test continued_fraction for the reciprocal of a decimal number (1/Fraction("2.25"))."""
    # Expected: [0, 2, 4]
    result = continued_fraction(1/Fraction("2.25"))
    assert result == [0, 2, 4]

def test_continued_fraction_fraction_string():
    """Test continued_fraction for a fraction provided as a string (Fraction("415/93"))."""
    # Expected: [4, 2, 6, 7]
    result = continued_fraction(Fraction("415/93"))
    assert result == [4, 2, 6, 7]

def test_continued_fraction_zero():
    """Test continued_fraction for zero (Fraction(0))."""
    # Expected: [0]
    result = continued_fraction(Fraction(0))
    assert result == [0]

def test_continued_fraction_positive_decimal_fraction():
    """Test continued_fraction for a positive fraction represented by a float (Fraction(0.75))."""
    # Expected: [0, 1, 3]
    result = continued_fraction(Fraction(0.75))
    assert result == [0, 1, 3]

def test_continued_fraction_negative_decimal():
    """Test continued_fraction for a negative decimal number (Fraction("-2.25"))."""
    # Expected: [-3, 1, 3]
    result = continued_fraction(Fraction("-2.25"))
    assert result == [-3, 1, 3]

def test_continued_fraction_negative_integer():
    """Test continued_fraction for a negative integer."""
    # Test case: -2.0
    result = continued_fraction(Fraction(-2))
    # -2 = floor(-2/1) * 1 + remainder -> -2. numerator becomes 0.
    # floor(-2/1) = -2. list=[-2]. numerator = -2 - (-2)*1 = 0. Break.
    assert result == [-2]

def test_continued_fraction_fraction_with_negative_denominator():
    """Test continued_fraction for a fraction resulting in a negative integer part."""
    # Test case: -1/2 = -0.5
    # -0.5 = floor(-0.5) * 1 + remainder -> -1. numerator = -0.5 - (-1)*1 = 0.5
    # Next iteration: 1/0.5 = 2.
    # Expected: [-1, 2]
    result = continued_fraction(Fraction(-1, 2))
    assert result == [-1, 2]

def test_continued_fraction_fraction_with_negative_numerator():
    """Test continued_fraction for a fraction resulting in a negative integer part."""
    # Test case: -3/2 = -1.5
    # -1.5 = floor(-1.5) * 1 + remainder -> -2. numerator = -1.5 - (-2)*1 = 0.5
    # Next iteration: 1/0.5 = 2.
    # Expected: [-2, 2]
    result = continued_fraction(Fraction(-3, 2))
    assert result == [-2, 2]