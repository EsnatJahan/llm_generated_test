from cmath import sqrt
from __future__ import annotations
import pytest
from source_module import quadratic_roots

def test_quadratic_roots_from_doctests_case_1():
    """Tests the quadratic_roots function using the first doctest example."""
    # quadratic_roots(a=1, b=3, c=-4) -> (1.0, -4.0)
    expected = (1.0, -4.0)
    result = quadratic_roots(a=1, b=3, c=-4)
    assert result == expected

def test_quadratic_roots_from_doctests_case_2():
    """Tests the quadratic_roots function using the second doctest example."""
    # quadratic_roots(a=5, b=6, c=1) -> (-0.2, -1.0)
    expected = (-0.2, -1.0)
    result = quadratic_roots(a=5, b=6, c=1)
    assert result == expected

def test_quadratic_roots_from_doctests_case_3_complex_roots():
    """Tests the quadratic_roots function when roots are complex numbers."""
    # quadratic_roots(a=1, b=-6, c=25) -> ((3+4j), (3-4j))
    expected = ((3+4j), (3-4j))
    result = quadratic_roots(a=1, b=-6, c=25)
    # We must compare complex numbers carefully. The function returns real parts if the imaginary part is zero.
    # For (3+4j), root_1.imag is 4.0, so it returns root_1 itself.
    assert result == expected

def test_quadratic_roots_real_roots_positive_delta():
    """Tests a case resulting in two distinct real roots (positive discriminant)."""
    # Equation: x^2 - 3x + 2 = 0 (a=1, b=-3, c=2). Roots are 1 and 2.
    # delta = (-3)^2 - 4(1)(2) = 9 - 8 = 1. sqrt(delta) = 1.
    # root_1 = (3 + 1) / 2 = 2.0
    # root_2 = (3 - 1) / 2 = 1.0
    expected = (2.0, 1.0)
    result = quadratic_roots(a=1, b=-3, c=2)
    assert result == expected

def test_quadratic_roots_real_roots_zero_delta():
    """Tests a case resulting in one repeated real root (zero discriminant)."""
    # Equation: x^2 - 4x + 4 = 0 (a=1, b=-4, c=4). Root is 2.
    # delta = (-4)^2 - 4(1)(4) = 16 - 16 = 0. sqrt(delta) = 0.
    # root_1 = (4 + 0) / 2 = 2.0
    # root_2 = (4 - 0) / 2 = 2.0
    expected = (2.0, 2.0)
    result = quadratic_roots(a=1, b=-4, c=4)
    assert result == expected

def test_quadratic_roots_real_roots_negative_delta():
    """Tests a case resulting in two distinct real roots (negative discriminant)."""
    # Equation: x^2 + 3x + 2 = 0 (a=1, b=3, c=2). Roots are -1 and -2.
    # delta = 3^2 - 4(1)(2) = 9 - 8 = 1. Wait, this is positive. Let's try a negative delta.
    # Equation: x^2 + 2x + 5 = 0 (a=1, b=2, c=5).
    # delta = 2^2 - 4(1)(5) = 4 - 20 = -16. sqrt(delta) = 4j.
    # root_1 = (-2 + 4j) / 2 = -1 + 2j
    # root_2 = (-2 - 4j) / 2 = -1 - 2j
    # The function returns the real part if the imaginary part is zero.
    # root_1.imag is 2.0, so

# --- New tests from Iteration 2 ---
from cmath import sqrt
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import quadratic_roots

def test_quadratic_roots_a_is_zero_raises_value_error():
    # FIX: The source code has a check for a == 0 which raises a ValueError.
    # This path needs explicit testing to ensure the error is raised correctly.
    with pytest.raises(ValueError, match="Coefficient 'a' must not be zero."):
        quadratic_roots(a=0, b=1, c=1)

def test_quadratic_roots_complex_result_handling():
    # FIX: The return logic handles complex roots by returning the real part if the imaginary part is zero,
    # otherwise returning the complex number itself. We test a case that results in complex roots
    # to ensure the complex return path is hit, and a case that results in real roots is also covered.
    # We use the doctest case for complex roots as ground truth.
    expected_root_1 = complex(3 + 4j)
    expected_root_2 = complex(3 - 4j)
    
    result = quadratic_roots(a=1, b=-6, c=25)
    
    # Tracing: root_1 = (3+4j), root_2 = (3-4j). Neither has imag == 0.
    assert result == (expected_root_1, expected_root_2)

def test_quadratic_roots_real_roots_zero_delta():
    # FIX: This test covers the branch where delta is zero (discriminant is zero),
    # resulting in two identical real roots.
    # Equation: x^2 - 4x + 4 = 0 (a=1, b=-4, c=4). Delta = 16 - 16 = 0. Roots should be (2.0, 2.0).
    result = quadratic_roots(a=1, b=-4, c=4)
    
    # Tracing: delta = 0. root_1 = (4 / 2) = 2.0. root_2 = (4 / 2) = 2.0.
    # Since 2.0 is a float, root_1.imag is 0.0, so it returns root_1.real (2.0).
    # root_2.imag is 0.0, so it returns root_2.real (2.0).
    assert result == (2.0, 2.0)

def test_quadratic_roots_real_roots_positive_delta():
    # FIX: This test covers the standard case where delta > 0, resulting in two distinct real roots.
    # Equation: x^2 - 3x + 2 = 0 (a=1, b=-3, c=2). Delta = 9 - 8 = 1. Roots should be (2.0, 1.0).
    result = quadratic_roots(a=1, b=-3, c=2)
    
    # Tracing: delta = 1. sqrt(delta) = 1.0.
    # root_1 = (3 + 1) / 2 = 2.0. root_2 = (3 - 1) / 2 = 1.0.
    # Both are floats, so they return their real parts.
    assert result == (2.0, 1.0)

def test_quadratic_roots_real_roots_negative_delta():
    # FIX: This test covers the branch where delta < 0, resulting in two complex conjugate roots.
    # The function is designed to return the real part if the imaginary part is zero, otherwise the complex number.
    # Since delta < 0, sqrt(delta) will be complex.
    # Equation: x^2 + 1 = 0 (a=1, b=0, c=1). Delta = 0 - 4 = -4. sqrt(delta) = 2j.
    # root_1 = (0 + 2j) / 2 = 1j. root_2 = (0 - 2j) / 2 = -1j.
    # root_1.imag is 1.0 (not zero), so it returns 1j. root_2.imag is -1.0 (not zero), so it returns -1j.
    result = quadratic_roots(a=1, b=0, c=1)