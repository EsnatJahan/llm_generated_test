import matplotlib.pyplot
from typing import Any
from collections.abc import Callable
import pytest
import numpy as np
from source_module import eval_exponential, eval_quadratic_polynomial, prepare_grid, iterate_function, show_results, ignore_overflow_warnings

def test_eval_exponential_basic_cases():
    """Test basic evaluation of the exponential map function."""
    # Based on doctest: float(eval_exponential(0, 0)) == 1.0
    assert float(eval_exponential(0, 0)) == 1.0

    # Based on doctest: bool(abs(eval_exponential(1, np.pi*1.j)) < 1e-15) == True
    result1 = eval_exponential(1, np.pi * 1.j)
    assert abs(result1) < 1e-15

    # Based on doctest: bool(abs(eval_exponential(1.j, 0)-1-1.j) < 1e-15) == True
    result2 = eval_exponential(1.j, 0)
    assert abs(result2 - (1 + 1.j)) < 1e-15

def test_eval_quadratic_polynomial_basic_cases():
    """Test basic evaluation of the quadratic polynomial function."""
    # Based on doctest: eval_quadratic_polynomial(0, 2) == 4
    assert eval_quadratic_polynomial(0, 2) == 4

    # Based on doctest: eval_quadratic_polynomial(-1, 1) == 0
    assert eval_quadratic_polynomial(-1, 1) == 0

    # Based on doctest: round(eval_quadratic_polynomial(1.j, 0).imag) == 1
    result_imag = eval_quadratic_polynomial(1.j, 0).imag
    assert round(result_imag) == 1

    # Based on doctest: round(eval_quadratic_polynomial(1.j, 0).real) == 0
    result_real = eval_quadratic_polynomial(1.j, 0).real
    assert round(result_real) == 0

def test_prepare_grid_output_shape_and_values():
    """Test the shape and content of the grid prepared by prepare_grid."""
    # Based on doctest: prepare_grid(1, 3) returns a specific array
    expected_grid = np.array([
        [-1.-1.j, -1.+0.j, -1.+1.j],
        [ 0.-1.j,  0.+0.j,  0.+1.j],
        [ 1.-1.j,  1.+0.j,  1.+1.j]
    ])
    result_grid = prepare_grid(1, 3)
    
    assert result_grid.shape == (3, 3)
    np.testing.assert_array_equal(result_grid, expected_grid)

def test_iterate_function_shape_and_values():
    """Test the shape and specific values returned by iterate_function."""
    # Based on doctest: iterate_function(eval_quadratic_polynomial, 0, 3, np.array([0,1,2])).shape == (3,)
    z0 = np.array([0, 1, 2])
    result = iterate_function(eval_quadratic_polynomial, 0, 3, z0)
    
    assert result.shape == (3,)
    
    # Based on doctest: complex(np.round(result[0])) == 0j
    assert np.isclose(result[0].real, 0.0) and np.isclose(result[0].imag, 0.0)
    
    # Based on doctest: complex(np.round(result[1])) == (1+0j)
    assert np.isclose(result[1].real, 1.0) and np.isclose(result[1].imag, 0.0)
    
    # Based on doctest: complex(np.round(result[2])) == (256+0j)
    assert np.isclose(result[2].real, 256.0) and np.isclose(result[2].imag, 0.0)

def test_iterate_function_with_infinity_handling():
    """Test iterate_function when infinity is set to handle overflows."""
    # Test case where infinity is set to a finite