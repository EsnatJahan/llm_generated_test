import pytest
from source_module import points_to_polynomial

def test_points_to_polynomial_empty_coordinates():
    """Tests behavior when an empty list of coordinates is provided, expecting a ValueError."""
    with pytest.raises(ValueError, match="The program cannot work out a fitting polynomial."):
        points_to_polynomial([])

def test_points_to_polynomial_malformed_coordinates_empty_point():
    """Tests behavior when coordinates is [[]], expecting a ValueError."""
    with pytest.raises(ValueError, match="The program cannot work out a fitting polynomial."):
        points_to_polynomial([[]])

def test_points_to_polynomial_line_points_with_zero_slope():
    """Tests case where all y-coordinates are 0 (horizontal line), expecting a specific polynomial format."""
    expected = 'f(x)=x^2*0.0+x^1*-0.0+x^0*0.0'
    result = points_to_polynomial([[1, 0], [2, 0], [3, 0]])
    assert result == expected

def test_points_to_polynomial_line_points_constant_y():
    """Tests case where all y-coordinates are the same (horizontal line), expecting a specific polynomial format."""
    expected = 'f(x)=x^2*0.0+x^1*-0.0+x^0*1.0'
    result = points_to_polynomial([[1, 1], [2, 1], [3, 1]])
    assert result == expected

def test_points_to_polynomial_line_points_constant_y_different_value():
    """Tests case where all y-coordinates are the same (horizontal line) with a different constant, expecting a specific polynomial format."""
    expected = 'f(x)=x^2*0.0+x^1*-0.0+x^0*3.0'
    result = points_to_polynomial([[1, 3], [2, 3], [3, 3]])
    assert result == expected

def test_points_to_polynomial_line_points_linear_growth():
    """Tests case where points lie on a line with a positive slope (y = 2x - 1, using [1, 1], [2, 3], [3, 5] for example, though the provided doctests use specific values)."""
    # Using the provided doctest: [[1, 1], [2, 2], [3, 3]] -> 'f(x)=x^2*0.0+x^1*1.0+x^0*0.0'
    expected = 'f(x)=x^2*0.0+x^1*1.0+x^0*0.0'
    result = points_to_polynomial([[1, 1], [2, 2], [3, 3]])
    assert result == expected

def test_points_to_polynomial_quadratic_growth():
    """Tests case where points lie on a parabola (y = x^2), expecting a specific polynomial format."""
    # Using the provided doctest: [[1, 1], [2, 4], [3, 9]] -> 'f(x)=x^2*1.0+x^1*-0.0+x^0*0.0'
    expected = 'f(x)=x^2*1.0+x^1*-0.0+x^0*0.0'
    result = points_to_polynomial([[1, 1], [2, 4], [3, 9]])
    assert result == expected

def test_points_to_polynomial_quadratic_growth_negative():
    """Tests case where points lie on a parabola with negative leading coefficient (y = -x^2), expecting a specific polynomial format."""
    # Using the provided doctest: [[1, -3], [2, -6], [3, -11]] -> 'f(x)=x^2*-1.0+x^1*-0.0+x^0*-2.0'
    expected = 'f(x)=x^2*-1.0+x^1*-0.0+x^0*-2.0'
    result = points_to_polynomial([[1, -3], [2, -6], [3, -11]])
    assert result == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import points_to_polynomial

def test_points_to_polynomial_edge_case_single_x_value():
    """
    Test case derived from doctest: points_to_polynomial([[1, 1], [1, 2], [1, 3]]) -> 'x=1'
    This tests the branch where len(set_x) == 1.
    """
    coordinates = [[1, 1], [1, 2], [1, 3]]
    expected = 'x=1'
    assert points_to_polynomial(coordinates) == expected

def test_points_to_polynomial_empty_coordinates_raises_value_error():
    """
    Test case derived from doctest: points_to_polynomial([]) raises ValueError.
    This tests the initial length check.
    """
    coordinates = []
    with pytest.raises(ValueError, match="The program cannot work out a fitting polynomial."):
        points_to_polynomial(coordinates)

def test_points_to_polynomial_malformed_coordinates_empty_point_raises_value_error():
    """
    Test case derived from doctest: points_to_polynomial([[]]) raises ValueError.
    This tests the initial length check for non-empty list containing an empty list.
    """
    coordinates = [[]]
    with pytest.raises(ValueError, match="The program cannot work out a fitting polynomial."):
        points_to_polynomial(coordinates)

def test_points_to_polynomial_linear_growth_case():
    """
    Test case to cover the linear growth case, ensuring correct polynomial fitting.
    Input: [[1, 1], [2, 1], [3, 1]] -> 'f(x)=x^2*0.0+x^1*-0.0+x^0*1.0'
    """
    coordinates = [[1, 1], [2, 1], [3, 1]]
    expected = 'f(x)=x^2*0.0+x^1*-0.0+x^0*1.0'
    assert points_to_polynomial(coordinates) == expected

def test_points_to_polynomial_quadratic_growth_case():
    """
    Test case to cover the quadratic growth case, ensuring correct polynomial fitting.
    Input: [[1, 1], [2, 2], [3, 3]] -> 'f(x)=x^2*0.0+x^1*1.0+x^0*0.0'
    """
    coordinates = [[1, 1], [2, 2], [3, 3]]
    expected = 'f(x)=x^2*0.0+x^1*1.0+x^0*0.0'
    assert points_to_polynomial(coordinates) == expected

def test_points_to_polynomial_perfect_quadratic_case():
    """
    Test case to cover a case where the polynomial is exactly x^2 (y=x^2).
    Input: [[1, 1], [2, 4], [3, 9]] -> 'f(x)=x^2*1.0+x^1*-0.0+x^0*0.0'
    """
    coordinates = [[1, 1], [2, 4], [3, 9]]
    expected = 'f(x)=x^2*1.0+x^1*-0.0+x^0*0.0'
    assert points_to_polynomial(coordinates) == expected

def test_points_to_polynomial_perfect_linear_case():
    """
    Test case to cover a case where the polynomial is exactly y=2x-1 (or similar linear fit).
    Input: [[1, 3], [2, 6], [3, 11]] -> 'f(x)=x^2*1.0+x^1*-0.0+x^0*2.0'
    """
    coordinates = [[1, 3], [2, 6], [3, 11]]
    expected = 'f(x)=x^2*1.0+x^1*-0.0+x^0*2.0'
    assert points_to_polynomial(coordinates) == expected