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
    assert result == expected_V

def test_cholesky_decomposition_2x2_matrix():
    """
    Tests the decomposition for a simple 2x2 positive-definite matrix.
    A = [[2, 1], [1, 2]] -> V = [[1.414..., 0], [0.707..., 1.0]] (approx)
    """
    A = [
        [2.0, 1.0],
        [1.0, 2.0]
    ]
    result = cholesky_decomposition(A)
    
    # Expected values derived from calculation:
    # V[0][0] = sqrt(A[0][0]) = sqrt(2) approx 1.41421356
    # V[1][0] = (A[1][0] - 0) / V[0][0] = 1 / sqrt(2) approx 0.70710678
    # V[1][1] = sqrt(A[1][1] - V[1][0]^2) = sqrt(2 - (1/2)) = sqrt(1.5) approx 1.22474487
    
    expected_V = [
        [math.sqrt(2), 0.0],
        [1.0 / math.sqrt(2), math.sqrt(1.5)]
    ]
    
    assert result is not None
    assert len(result) == 2
    assert math.isclose(result[0][0], math.sqrt(2))
    assert math.isclose(result[0][1], 0.0)
    assert math.isclose(result[1][0], 1.0 / math.sqrt(2))
    assert math.isclose(result[1][1], math.sqrt(1.5))


def test_cholesky_decomposition_non_positive_definite_diagonal():
    """
    Tests case where the diagonal element leads to a non-positive value during decomposition,
    expecting None return.
    """
    A = [
        [1.0, 0.0],
        [0.0, -1.0]  # Not positive definite
    ]
    result = cholesky_decomposition(A)
    assert result is None

def test_cholesky_decomposition_non_positive_definite_off_diagonal():
    """
    Tests case where the calculated sum_diagonal_element is non-positive,
    expecting None return.
    """
    # A = [[1, 2], [2, 1]] -> V[0][0] = 1. V[1][0] = 2/1 = 2.
    # V[1][1] calculation: A[1][1] - V[1][0]^2 = 1 - 2^2 = -3. Should fail.
    A = [
        [1.0, 2.0],
        [2.0, 1.0]
    ]
    result = cholesky_decomposition(A)
    assert result is None

def test_cholesky_decomposition_non_square_matrix():
    """
    Tests case where the input matrix is not square (ragged array check).
    """
    A = [
        [1.0, 2.0],
        [3.0]  # Ragged
    ]
    result = cholesky_decomposition(A)
    assert result is None