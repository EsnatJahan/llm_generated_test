from __future__ import annotations
import pytest
from cmath import sqrt
from source_module import quadratic_roots

def test_quadratic_roots_from_doctest_1():
    """Tests quadratic_roots with coefficients (1, 3, -4) as per doctest."""
    expected = (1.0, -4.0)
    result = quadratic_roots(a=1, b=3, c=-4)
    assert result == expected

def test_quadratic_roots_from_doctest_2():
    """Tests quadratic_roots with coefficients (5, 6, 1) as per doctest."""
    expected = (-0.2, -1.0)
    result = quadratic_roots(a=5, b=6, c=1)
    # Use pytest.approx for floating point comparisons if necessary, 
    # but direct comparison might work if the implementation is exact.
    # Based on the doctest, we expect exact matches or close enough.
    assert result == expected

def test_quadratic_roots_from_doctest_3_complex_roots():
    """Tests quadratic_roots with coefficients (1, -6, 25) resulting in complex roots."""
    expected = ((3+4j), (3-4j))
    result = quadratic_roots(a=1, b=-6, c=25)
    # Since the function returns complex numbers if the imaginary part is non-zero,
    # we check for equality of complex tuples.
    assert result == expected

def test_quadratic_roots_a_is_zero_raises_value_error():
    """Tests that a ValueError is raised when coefficient a is zero."""
    with pytest.raises(ValueError, match="Coefficient 'a' must not be zero."):
        quadratic_roots(a=0, b=1, c=1)

def test_quadratic_roots_discriminant_is_zero():
    """Tests a case where the discriminant is zero (one repeated real root)."""
    # Equation: x^2 - 4x + 4 = 0 (a=1, b=-4, c=4). Delta = 16 - 16 = 0.
    # Roots should be (-(-4)) / (2*1) = 2.0 and (-(-4)) / (2*1) = 2.0
    expected = (2.0, 2.0)
    result = quadratic_roots(a=1, b=-4, c=4)
    assert result == expected

def test_quadratic_roots_negative_coefficients():
    """Tests quadratic_roots with negative coefficients."""
    # Equation: -x^2 - 6x + 25 = 0 (a=-1, b=-6, c=25). Delta = 36 - 4(-1)(25) = 36 + 100 = 136
    # sqrt(136) approx 11.66
    # Root 1 = (6 + sqrt(136)) / (-2) approx (6 + 11.66) / (-2) = -8.83
    # Root 2 = (6 - sqrt(136)) / (-2) approx (6 - 11.66) / (-2) = 2.83
    
    # Since the function returns real parts if imag is zero, we check the calculated values.
    result = quadratic_roots(a=-1, b=-6, c=25)
    
    # Manual calculation check:
    # delta = (-6)^2 - 4*(-1)*(25) = 36 + 100 = 136
    # sqrt(136) = 2 * sqrt(34)
    # root_1 = (6 + sqrt(136)) / (-2) = -3 - sqrt(34) approx -8.83095
    # root_2 = (6 - sqrt(136)) / (-2) = -3 + sqrt(34) approx 2.83095
    
    expected_root_1 = (-3 - sqrt(34))
    expected_root_2 = (-3 + sqrt(34))
    
    # The function returns real parts if imag is zero. Since delta > 0, roots are real.
    assert result[0] == pytest.approx(expected_root_1)