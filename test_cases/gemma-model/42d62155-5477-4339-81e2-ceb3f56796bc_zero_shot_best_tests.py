from doctest import testmod
from math import sqrt
import pytest
from source_module import factors_of_a_number

def test_factors_of_a_number_one():
    """Test case for the input number 1, which should return [1]."""
    expected = [1]
    assert factors_of_a_number(1) == expected

def test_factors_of_a_number_prime():
    """Test case for a prime number (5), which should return [1, 5]."""
    expected = [1, 5]
    assert factors_of_a_number(5) == expected

def test_factors_of_a_number_composite_small():
    """Test case for a small composite number (4), checking factors."""
    # Factors of 4 are 1, 2, 4
    expected = [1, 2, 4]
    assert factors_of_a_number(4) == expected

def test_factors_of_a_number_composite_medium():
    """Test case for a medium composite number (12), checking factors."""
    # Factors of 12 are 1, 2, 3, 4, 6, 12
    expected = [1, 2, 3, 4, 6, 12]
    assert factors_of_a_number(12) == expected

def test_factors_of_a_number_example_24():
    """Test case for the example number 24, verifying the full set of factors."""
    expected = [1, 2, 3, 4, 6, 8, 12, 24]
    assert factors_of_a_number(24) == expected

def test_factors_of_a_number_negative_number():
    """Test case for a negative number (-24), which should return an empty list."""
    expected = []
    assert factors_of_a_number(-24) == expected

def test_factors_of_a_number_zero():
    """Test case for input 0, which should return an empty list based on the logic (num < 1)."""
    expected = []
    assert factors_of_a_number(0) == expected

def test_factors_of_a_number_large_prime():
    """Test case for a larger prime number (17)."""
    # Factors should be [1, 17]
    expected = [1, 17]
    assert factors_of_a_number(17) == expected

def test_factors_of_a_number_perfect_square():
    """Test case for a perfect square (9), checking factors."""
    # Factors of 9 are 1, 3, 9
    expected = [1, 3, 9]
    assert factors_of_a_number(9) == expected

def test_factors_of_a_number_large_composite():
    """Test case for a larger composite number (36), checking factors."""
    # Factors of 36 are 1, 2, 3, 4, 6, 9, 12, 18, 36
    expected = [1, 2, 3, 4, 6, 9, 12, 18, 36]
    assert factors_of_a_number(36) == expected