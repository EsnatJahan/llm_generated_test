import pytest
from fractions import Fraction
from typing import Dict, Union
from polynomial import Monomial, Polynomial
from gcd import lcm

from source_module import cycle_product, cycle_product_for_two_polynomials, cycle_index_sym_helper, get_cycle_index_sym

def test_cycle_product_simple_case():
    """Test cycle_product with simple monomials."""
    # m1: x1^1 (Monomial({1: 1}, Fraction(1, 1)))
    m1 = Monomial({1: 1}, Fraction(1, 1))
    # m2: x2^1 (Monomial({2: 1}, Fraction(1, 1)))
    m2 = Monomial({2: 1}, Fraction(1, 1))
    # lcm(1, 2) = 2, g = (1*2)/2 = 1
    # Result: x2^1
    expected = Monomial({2: 1}, Fraction(1, 1))
    result = cycle_product(m1, m2)
    assert result == expected

def test_cycle_product_with_same_variable():
    """Test cycle_product when monomials share variables."""
    # m1: x1^2 (Monomial({1: 2}, Fraction(1, 1)))
    m1 = Monomial({1: 2}, Fraction(1, 1))
    # m2: x1^3 (Monomial({1: 3}, Fraction(1, 1)))
    m2 = Monomial({1: 3}, Fraction(1, 1))
    # lcm(1, 1) = 1, g = (1*3)/1 = 3
    # Result: x1^3 * x1^3 * 3 = x1^6 * 3
    expected = Monomial({1: 6}, Fraction(3, 1))
    result = cycle_product(m1, m2)
    assert result == expected

def test_cycle_product_with_different_coefficients():
    """Test cycle_product with different initial coefficients."""
    # m1: x1^1 (Monomial({1: 1}, Fraction(2, 1)))
    m1 = Monomial({1: 1}, Fraction(2, 1))
    # m2: x2^1 (Monomial({2: 1}, Fraction(3, 1)))
    m2 = Monomial({2: 1}, Fraction(3, 1))
    # lcm(1, 2) = 2, g = (1*3)/2 = 1.5 (Fraction(3, 2))
    # Result coeff: (2/1) * (3/1) * (3/2) = 9/1
    # Result: x2^1 * 9
    expected = Monomial({2: 1}, Fraction(9, 1))
    result = cycle_product(m1, m2)
    assert result == expected

def test_cycle_product_multiple_variables():
    """Test cycle_product with multiple variables."""
    # m1: x1^1 * x2^1 (Monomial({1: 1, 2: 1}, Fraction(1, 1)))
    m1 = Monomial({1: 1, 2: 1}, Fraction(1, 1))
    # m2: x1^1 * x3^1 (Monomial({1: 1, 3: 1}, Fraction(1, 1)))
    m2 = Monomial({1: 1, 3: 1}, Fraction(1, 1))

    # (i=1, j=1): lcm=1, g=1. Term: x1^1 * x1^1 * 1 = x1^2
    # (i=1, j=3): lcm=3, g=1/3. Term: x1^1 * x3^1 * (1/3) = x1^1 * x3^1 * (1/3)
    # (i=2, j=1): lcm=2, g=1. Term: x1^1 * x2^1 * 1 = x1^1 * x2^1
    # (i=2, j=3): lcm=6, g=1/3. Term: x2^1 * x3^1 * (1