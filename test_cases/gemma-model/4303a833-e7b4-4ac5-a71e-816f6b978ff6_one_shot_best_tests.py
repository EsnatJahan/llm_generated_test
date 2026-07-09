import pytest
import math
from source_module import cholesky_decomposition

def test_cholesky_decomposition_example_case():
    """
    Tests the cholesky_decomposition function with the example matrix provided in the docstring.
    """
    A = [
        [4.0, 12.0, -16.0],
        [12.0, 37.0, -43.0],
        [-16.0, -43.0, 98.0]
    ]
    expected_V = [
        [2.0, 0.0, 0.0],
        [6.0, 1.0, 0.0],
        [-8.0, 5.0, 3.0]
    ]
    result = cholesky_decomposition(A)
    
    assert result is not None
    
    # Check if the result matches the expected matrix (using tolerance for float comparison)
    for i in range(len(result)):
        for j in range(len(result[i])):
            assert math.isclose(result[i][j], expected_V[i][j], rel_tol=1e-9)

def test_cholesky_decomposition_2x2_case():
    """
    Tests the decomposition for a simple 2x2 positive-definite matrix.
    A = [[25, 15], [15, 18]] -> V = [[5, 0], [3, 3]]
    """
    A = [
        [25.0, 15.0],
        [15.0, 18.0]
    ]
    expected_V = [
        [5.0, 0.0],
        [3.0, 3.0]
    ]
    result = cholesky_decomposition(A)
    
    assert result is not None
    
    for i in range(2):
        for j in range(2):
            assert math.isclose(result[i][j], expected_V[i][j], rel_tol=1e-9)

def test_cholesky_decomposition_non_positive_definite_diagonal():
    """
    Tests the case where the diagonal element leads to a non-positive value during decomposition,
    which should return None.
    A = [[1, 0], [0, -1]] (Not positive definite)
    """
    A = [
        [1.0, 0.0],
        [0.0, -1.0]
    ]
    result = cholesky_decomposition(A)
    assert result is None

def test_cholesky_decomposition_singular_matrix():
    """
    Tests a matrix that is singular or not positive definite, leading to a non-positive value.
    A = [[1, 1], [1, 1]] (Not positive definite)
    """
    A = [
        [1.0, 1.0],
        [1.0, 1.0]
    ]
    # In the first step (j=0): V[0][0] = sqrt(A[0][0]) = 1.0
    # In the second step (j=1): sum_diagonal_element = A[1][1] - V[1][0]^2 = 1.0 - (0/1.0)^2 = 1.0
    # V[1][1] = sqrt(1.0) = 1.0. This case should succeed. Let's try a clearer failure case.

    # Test case designed to fail early: A[0][0] <= 0
    A_fail_diag = [
        [0.0, 1.0],
        [1.0, 1.0]
    ]
    result = cholesky_decomposition(A_fail_diag)
    assert result is None

def test_cholesky_decomposition_non_square_matrix():
    """
    Tests the case where the input matrix is not square (mismatch in row/column lengths).
    """
    A_non_square = [
        [1.0, 2.0],
        [3.0, 4.0],
        [5.0, 6.0]
    ]
    result = cholesky_decomposition(A_non_square)
    assert result is None