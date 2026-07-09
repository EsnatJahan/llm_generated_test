import pytest
from fractions import Fraction
from typing import Dict, Union
from polynomial import Monomial, Polynomial
from gcd import lcm

from source_module import cycle_product, cycle_product_for_two_polynomials, cycle_index_sym_helper, get_cycle_index_sym

def test_cycle_product_simple_case():
    """Test cycle_product with simple monomials."""
    # m1: x1^1, m2: x2^1. lcm(1, 2)=2, gcd(1, 2)=1. Result: x2^1
    m1 = Monomial({1: 1}, Fraction(1, 1))
    m2 = Monomial({2: 1}, Fraction(1, 1))
    expected = Monomial({2: 1}, Fraction(1, 1))
    result = cycle_product(m1, m2)
    assert result == expected

def test_cycle_product_with_overlap():
    """Test cycle_product where LCM is the same for multiple pairs."""
    # m1: x1^1, m2: x1^1. lcm(1, 1)=1, gcd(1, 1)=1. Result: x1^1
    m1 = Monomial({1: 1}, Fraction(1, 1))
    m2 = Monomial({1: 1}, Fraction(1, 1))
    expected = Monomial({1: 1}, Fraction(1, 1))
    result = cycle_product(m1, m2)
    assert result == expected

def test_cycle_product_with_coefficients():
    """Test cycle_product with non-unit coefficients."""
    # m1: x1^2, m2: x1^1. lcm(1, 1)=1, gcd(2, 1)=1. Result: x1^1 * (2 * 1) = x1^1 * 2
    m1 = Monomial({1: 2}, Fraction(2, 1))
    m2 = Monomial({1: 1}, Fraction(1, 1))
    expected = Monomial({1: 1}, Fraction(2, 1))
    result = cycle_product(m1, m2)
    assert result == expected

def test_cycle_product_with_multiple_variables():
    """Test cycle_product with multiple variables."""
    # m1: x1^1, x2^1. m2: x1^1, x3^1.
    # Pair (x1, x1): lcm=1, gcd=1. Term: x1^1 * x1^1 * 1 = x1^2
    # Pair (x1, x3): lcm=3, gcd=1. Term: x3^1 * x1^1 * 1 = x1^1 * x3^1
    # Pair (x2, x1): lcm=1, gcd=1. Term: x1^1 * x2^1 * 1 = x1^1 * x2^1
    # Pair (x2, x3): lcm=6, gcd=1. Term: x6^1 * x2^1 * x3^1
    
    m1 = Monomial({1: 1, 2: 1}, Fraction(1, 1))
    m2 = Monomial({1: 1, 3: 1}, Fraction(1, 1))
    
    # Expected calculation based on implementation logic:
    # (i=1, j=1): k=1, g=1. result[1] += 1*1*1 = 1
    # (i=1, j=3): k=3, g=1. result[3] += 1*1*1 = 1
    # (i=2, j=1): k=1, g=1. result[1] += 1*1*1 = 1 (result[1] is now 2)
    # (i=2, j=3): k=6, g=1. result[6] += 1*1*1 = 1
    
    expected = Monomial({1: 2, 3: 1, 6: 1}, Fraction(1, 1))
    result = cycle_product(m1, m2)
    assert result == expected