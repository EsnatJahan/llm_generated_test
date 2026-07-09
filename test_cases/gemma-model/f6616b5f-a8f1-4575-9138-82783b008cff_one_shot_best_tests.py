import pytest
import math
from collections.abc import Callable
from source_module import intersection, f

def test_intersection_cubic_function_case_1():
    """Tests intersection with x^3 - 1, x0=-5, x1=5, expecting known result."""
    expected = 0.9999999999954654
    result = intersection(lambda x: x ** 3 - 1, -5, 5)
    assert result == pytest.approx(expected)

def test_intersection_cubic_function_case_2():
    """Tests intersection with x^3 - 1, x0=100, x1=200, expecting known result."""
    expected = 1.0000000000003888
    result = intersection(lambda x: x ** 3 - 1, 100, 200)
    assert result == pytest.approx(expected)

def test_intersection_quadratic_function_case_1():
    """Tests intersection with x^2 - 4x + 3, x0=0, x1=2, expecting known result."""
    expected = 0.9999999998088019
    result = intersection(lambda x: x ** 2 - 4 * x + 3, 0, 2)
    assert result == pytest.approx(expected)

def test_intersection_quadratic_function_case_2():
    """Tests intersection with x^2 - 4x + 3, x0=2, x1=4, expecting known result."""
    expected = 2.9999999998088023
    result = intersection(lambda x: x ** 2 - 4 * x + 3, 2, 4)
    assert result == pytest.approx(expected)

def test_intersection_quadratic_function_case_3():
    """Tests intersection with x^2 - 4x + 3, x0=4, x1=1000, expecting known result."""
    expected = 3.0000000001786042
    result = intersection(lambda x: x ** 2 - 4 * x + 3, 4, 1000)
    assert result == pytest.approx(expected)

def test_intersection_trigonometric_function_sin():
    """Tests intersection with math.sin, x0=-pi, x1=pi, expecting 0.0."""
    expected = 0.0
    result = intersection(math.sin, -math.pi, math.pi)
    assert result == pytest.approx(expected)

def test_intersection_trigonometric_function_cos_raises_error():
    """Tests intersection with math.cos, x0=-pi, x1=pi, expecting ZeroDivisionError."""
    with pytest.raises(ZeroDivisionError, match="float division by zero, could not find root"):
        intersection(math.cos, -math.pi, math.pi)

def test_f_function_basic_case():
    """Tests the function f(x) = x^3 - 2x - 5 at x=2, expecting -1.0."""
    expected = -1.0
    result = f(2)
    assert result == expected

def test_f_function_another_case():
    """Tests the function f(x) = x^3 - 2x - 5 at x=0."""
    # f(0) = 0^3 - 2(0) - 5 = -5.0
    expected = -5.0
    result = f(0)
    assert result == expected

def test_f_function_positive_root_search():
    """Tests f(x) for a value where the root is positive (e.g., x=3)."""
    # f(3) = 3^3 - 2(3) - 5 = 27 - 6 - 5 = 16
    expected = 16.0
    result = f(3)
    assert result == expected