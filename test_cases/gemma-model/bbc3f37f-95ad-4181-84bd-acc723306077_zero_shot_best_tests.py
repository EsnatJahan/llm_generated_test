import matplotlib.pyplot
from typing import Any
from collections.abc import Callable
import pytest
import numpy as np
from source_module import eval_exponential, eval_quadratic_polynomial, prepare_grid, iterate_function, show_results, ignore_overflow_warnings

def test_eval_exponential_basic():
    """Test basic evaluation of eval_exponential based on doctests."""
    # float(eval_exponential(0, 0)) == 1.0
    result1 = eval_exponential(0, 0)
    assert float(result1) == 1.0

    # bool(abs(eval_exponential(1, np.pi*1.j)) < 1e-15) == True
    result2 = eval_exponential(1, np.pi * 1.j)
    assert abs(result2) < 1e-15

    # bool(abs(eval_exponential(1.j, 0)-1-1.j) < 1e-15) == True
    result3 = eval_exponential(1.j, 0)
    expected3 = 1.j - 1 - 1.j
    assert abs(result3 - expected3) < 1e-15

def test_eval_quadratic_polynomial_basic():
    """Test basic evaluation of eval_quadratic_polynomial based on doctests."""
    # eval_quadratic_polynomial(0, 2) == 4
    result1 = eval_quadratic_polynomial(0, 2)
    assert result1 == 4

    # eval_quadratic_polynomial(-1, 1) == 0
    result2 = eval_quadratic_polynomial(-1, 1)
    assert result2 == 0

    # round(eval_quadratic_polynomial(1.j, 0).imag) == 1
    result3 = eval_quadratic_polynomial(1.j, 0)
    assert round(result3.imag) == 1

    # round(eval_quadratic_polynomial(1.j, 0).real) == 0
    assert round(result3.real) == 0

def test_prepare_grid_output_shape_and_values():
    """Test prepare_grid output shape and values based on doctests."""
    # prepare_grid(1, 3)
    grid = prepare_grid(1, 3)
    
    expected = np.array([
        [-1.-1.j, -1.+0.j, -1.+1.j],
        [ 0.-1.j,  0.+0.j,  0.+1.j],
        [ 1.-1.j,  1.+0.j,  1.+1.j]
    ])
    
    assert grid.shape == (3, 3)
    assert np.allclose(grid, expected)

def test_iterate_function_shape():
    """Test iterate_function returns the correct shape based on doctests."""
    # iterate_function(eval_quadratic_polynomial, 0, 3, np.array([0,1,2])).shape == (3,)
    z0 = np.array([0, 1, 2])
    result = iterate_function(eval_quadratic_polynomial, 0, 3, z0)
    assert result.shape == (3,)

def test_iterate_function_values():
    """Test iterate_function returns expected complex values based on doctests."""
    # Test case for z_0 = [0, 1, 2], params=0, iterations=3
    z0 = np.array([0, 1, 2])
    result = iterate_function(eval_quadratic_polynomial, 0, 3, z0)
    
    # complex(np.round(result[0])) == 0j
    assert np.isclose(result[0], 0.0)
    
    # complex(np.round(result[1])) == (1+0j)
    assert np.isclose(result[1], 1.0)
    
    # complex(np.round(result[2])) == (256+0j)
    assert np.isclose(result[2], 256.0)

def test_iterate_function_with_infinity_handling():
    """Test iterate_function when infinity is set."""
    # Test case where infinity is set to np.inf
    z0 = np.array([1.0])
    infinity_val = np.inf
    
    # Use eval_exponential

# --- New tests from Iteration 2 ---
from typing import Any
from collections.abc import Callable
import pytest
from unittest.mock import patch
import numpy as np
from source_module import (
    eval_exponential,
    eval_quadratic_polynomial,
    prepare_grid,
    iterate_function,
    show_results,
    ignore_overflow_warnings
)

def test_eval_exponential_basic():
    """Test basic functionality of eval_exponential using doctests."""
    # FIX: This test ensures the doctests for eval_exponential pass.
    assert float(eval_exponential(0, 0)) == 1.0
    assert bool(abs(eval_exponential(1, np.pi*1.j)) < 1e-15) is True
    assert bool(abs(eval_exponential(1.j, 0)-1-1.j) < 1e-15) is True

def test_eval_quadratic_polynomial_basic():
    """Test basic functionality of eval_quadratic_polynomial using doctests."""
    # This test covers the basic cases defined in the doctests.
    assert eval_quadratic_polynomial(0, 2) == 4
    assert eval_quadratic_polynomial(-1, 1) == 0
    assert round(eval_quadratic_polynomial(1.j, 0).imag) == 1
    assert round(eval_quadratic_polynomial(1.j, 0).real) == 0

def test_prepare_grid_output_shape_and_values():
    """Test prepare_grid functionality using its doctest."""
    # This test ensures the grid creation matches the expected output from the doctest.
    expected_grid = np.array([
        [ -1. -1.j, -1. + 0.j, -1. + 1.j],
        [  0. -1.j,   0. + 0.j,   0. + 1.j],
        [  1. -1.j,   1. + 0.j,   1. + 1.j]
    ])
    result = prepare_grid(1, 3)
    assert np.array_equal(result, expected_grid)

def test_iterate_function_shape():
    """Test iterate_function shape verification using its doctest."""
    # This test verifies the output shape of iterate_function as specified in the doctest.
    result = iterate_function(eval_quadratic_polynomial, 0, 3, np.array([0, 1, 2]))
    assert result.shape == (3,)

def test_iterate_function_values():
    """Test iterate_function values verification using its doctests."""
    # This test verifies the specific complex values returned by iterate_function.
    result = iterate_function(eval_quadratic_polynomial, 0, 3, np.array([0, 1, 2]))
    
    # Check the first element
    assert complex(np.round(result[0])) == 0j
    # Check the second element
    assert complex(np.round(result[1])) == (1 + 0j)
    # Check the third element
    assert complex(np.round(result[2])) == (256 + 0j)

def test_iterate_function_with_infinity_handling():
    """Test iterate_function when infinity handling is enabled."""
    # FIX: This test covers the path where infinity is provided to check the NaN/Inf replacement logic.
    # We use a function that will produce infinity to test the replacement logic.
    def always_inf(c, z):
        return np.inf

    z0 = np.array([1.0 + 1.0j])
    nb_iter = 1
    infinity_val = np.inf

    result = iterate_function(always_inf, 0, nb_iter, z0, infinity=infinity_val)
    
    # The result should be an array containing infinity
    assert np.isinf(result[0])
    assert result[0] == infinity_val

def test_show_results_plotting_call():
    """Test show_results by mocking matplotlib functions to ensure plotting logic is called correctly."""
    # FIX: Since show_results calls plt.matshow and plt.show(), we mock these to ensure they are called.