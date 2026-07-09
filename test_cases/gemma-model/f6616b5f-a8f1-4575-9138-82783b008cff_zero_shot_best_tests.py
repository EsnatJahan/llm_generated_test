import pytest
import math
from collections.abc import Callable
from source_module import intersection, f

def test_intersection_cubic_function_standard_case():
    """Tests intersection with f(x) = x^3 - 1, using inputs from doctest."""
    func = lambda x: x ** 3 - 1
    expected = 0.9999999999954654
    result = intersection(func, -5, 5)
    assert result == expected

def test_intersection_cubic_function_large_range():
    """Tests intersection with f(x) = x^3 - 1 over a large range."""
    func = lambda x: x ** 3 - 1
    expected = 1.0000000000003888
    result = intersection(func, 100, 200)
    assert result == expected

def test_intersection_quadratic_function_case_1():
    """Tests intersection with f(x) = x^2 - 4x + 3, using inputs from doctest."""
    func = lambda x: x ** 2 - 4 * x + 3
    expected = 0.9999999998088019
    result = intersection(func, 0, 2)
    assert result == expected

def test_intersection_quadratic_function_case_2():
    """Tests intersection with f(x) = x^2 - 4x + 3, using inputs from doctest."""
    func = lambda x: x ** 2 - 4 * x + 3
    expected = 2.9999999998088023
    result = intersection(func, 2, 4)
    assert result == expected

def test_intersection_quadratic_function_case_3():
    """Tests intersection with f(x) = x^2 - 4x + 3, using inputs from doctest."""
    func = lambda x: x ** 2 - 4 * x + 3
    expected = 3.0000000001786042
    result = intersection(func, 4, 1000)
    assert result == expected

def test_intersection_trigonometric_function_sin():
    """Tests intersection with math.sin, expecting root at 0.0."""
    func = math.sin
    expected = 0.0
    result = intersection(func, -math.pi, math.pi)
    assert result == expected

def test_intersection_trigonometric_function_cos_raises_error():
    """Tests intersection with math.cos, expecting ZeroDivisionError as per doctest."""
    func = math.cos
    with pytest.raises(ZeroDivisionError, match="float division by zero, could not find root"):
        intersection(func, -math.pi, math.pi)

def test_intersection_zero_division_error_condition():
    """Tests intersection where function(x_n1) == function(x_n) should raise ZeroDivisionError."""
    func = lambda x: x
    with pytest.raises(ZeroDivisionError, match="float division by zero, could not find root"):
        intersection(func, 1.0, 1.0)

def test_intersection_zero_division_error_condition_via_equality():
    """Tests intersection where function(x_n1) == function(x_n) should raise ZeroDivisionError."""
    func = lambda x: 5.0
    with pytest.raises(ZeroDivisionError, match="float division by zero, could not find root"):
        intersection(func, 1.0, 2.0)

def test_f_function_standard_case():
    """Tests the function f(x) = x^3 - 2x - 5 at x=2, expecting -1.0."""
    x0 = 2.0
    expected = -1.0
    result = f(x0)
    assert result == expected

def test_f_function_other_values():
    """Tests f(x) for other values."""
    # f(0) = 0^3 - 2(0) - 5 = -5
    assert f(0.0) == -5.0
    # f(3) = 3^3 - 2(3) - 5 =