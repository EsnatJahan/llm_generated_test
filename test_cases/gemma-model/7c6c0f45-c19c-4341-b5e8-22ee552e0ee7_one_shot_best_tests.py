from typing import Any
import pytest
import numpy as np
from source_module import _is_matrix_spd, _create_spd_matrix, conjugate_gradient

def test_is_matrix_spd_true_case():
    """Tests _is_matrix_spd with a matrix known to be SPD."""
    matrix = np.array([
        [4.12401784, -5.01453636, -0.63865857],
        [-5.01453636, 12.33347422, -3.40493586],
        [-0.63865857, -3.40493586,  5.78591885]
    ])
    assert _is_matrix_spd(matrix) is True

def test_is_matrix_spd_false_case():
    """Tests _is_matrix_spd with a matrix known not to be SPD (due to negative eigenvalues)."""
    matrix = np.array([
        [0.34634879,  1.96165514,  2.18277744],
        [0.74074469, -1.19648894, -1.34223498],
        [-0.7687067 ,  0.06018373, -1.16315631]
    ])
    assert _is_matrix_spd(matrix) is False

def test_is_matrix_spd_not_symmetric():
    """Tests _is_matrix_spd with a non-symmetric matrix."""
    matrix = np.array([
        [1, 2],
        [3, 4]
    ])
    # Should return False because it's not symmetric
    assert _is_matrix_spd(matrix) is False

def test_is_matrix_spd_identity_matrix():
    """Tests _is_matrix_spd with a positive definite identity matrix."""
    matrix = np.eye(3)
    assert _is_matrix_spd(matrix) is True

def test_create_spd_matrix_dimension_3():
    """Tests _create_spd_matrix for dimension 3 and verifies the result is SPD."""
    dimension = 3
    spd_matrix = _create_spd_matrix(dimension)
    # Check shape
    assert spd_matrix.shape == (dimension, dimension)
    # Check if the created matrix is indeed SPD
    assert _is_matrix_spd(spd_matrix) is True

def test_create_spd_matrix_dimension_1():
    """Tests _create_spd_matrix for dimension 1."""
    dimension = 1
    spd_matrix = _create_spd_matrix(dimension)
    assert spd_matrix.shape == (1, 1)
    assert _is_matrix_spd(spd_matrix) is True

def test_conjugate_gradient_known_values():
    """Tests conjugate_gradient using the specific values provided in the documentation."""
    spd_matrix = np.array([
        [8.73256573, -5.02034289, -2.68709226],
        [-5.02034289,  3.78188322,  0.91980451],
        [-2.68709226,  0.91980451,  1.94746467]
    ])
    b = np.array([
        [-5.80872761],
        [ 3.23807431],
        [ 1.95381422]
    ])
    expected_x = np.array([[-0.63114139], [-0.01561498], [ 0.13979294]])
    
    # Use a reasonable iteration limit and tolerance for this test
    x = conjugate_gradient(spd_matrix, b, max_iterations=1000, tol=1e-08)
    
    # Use np.allclose for floating point comparison