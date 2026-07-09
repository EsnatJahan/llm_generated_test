from doctest import testmod
from math import sqrt
import pytest
from source_module import factors_of_a_number

def test_factors_of_a_number_one():
    """Test case for the number 1, which should return [1]."""
    expected = [1]
    assert factors_of_a_number(1) == expected

def test_factors_of_a_number_prime():
    """Test case for a prime number (5), which should return [1, 5]."""
    expected = [1, 5]
    assert factors_of_a_number(5) == expected

def test_factors_of_a_number_composite():
    """Test case for a composite number (24), checking all factors."""
    expected = [1, 2, 3, 4, 6, 8, 12, 24]
    assert factors_of_a_number(24) == expected

def test_factors_of_a_number_negative():
    """Test case for a negative number (-24), which should return an empty list."""
    expected = []
    assert factors_of_a_number(-24) == expected

def test_factors_of_a_number_zero():
    """Test case for zero, which should return an empty list based on the implementation (num < 1 check)."""
    # The implementation checks if num < 1, so 0 should return []
    expected = []
    assert factors_of_a_number(0) == expected

def test_factors_of_a_number_large_composite():
    """Test case for a larger composite number to ensure correctness."""
    # Factors of 36: 1, 2, 3, 4, 6, 9, 12, 18, 36
    expected = [1, 2, 3, 4, 6, 9, 12, 18, 36]
    assert factors_of_a_number(36) == expected

def test_factors_of_a_number_large_prime():
    """Test case for a larger prime number (17)."""
    # Factors of 17: 1, 17
    expected = [1, 17]
    assert factors_of_a_number(17) == expected

def test_factors_of_a_number_perfect_square():
    """Test case for a perfect square (9), ensuring duplicate factors (3 and 3) are handled correctly."""
    # Factors of 9: 1, 3, 9
    expected = [1, 3, 9]
    assert factors_of_a_number(9) == expected

def test_factors_of_a_number_large_number():
    """Test case for a moderately large number (100)."""
    # Factors of 100: 1, 2, 4, 5, 10, 20, 25, 50, 100
    expected = [1, 2, 4, 5, 10, 20, 25, 50, 100]
    assert factors_of_a_number(100) == expected