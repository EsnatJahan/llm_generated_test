import pytest
import numpy as np
from source_module import qr_householder

def test_qr_householder_docstring_example():
    """
    Tests the function with the example provided in the docstring to ensure
    the decomposition is mathematically correct.
    """
    A = np.array([[12, -51, 4], [6, 167, -68], [-4, 24, -41]], dtype=float)
    Q, R = qr_householder(A)

    # Check that the decomposition is correct: Q @ R should approximate A
    assert np.allclose(Q @ R, A)

    # Check that Q is orthogonal: Q @ Q.T should be identity
    assert np.allclose(Q @ Q.T, np.eye(A.shape[0]))

    # Check that Q is orthogonal (transpose check): Q.T @ Q should be identity
    assert np.allclose(Q.T @ Q, np.eye(A.shape[0]))

    # Check that R is upper triangular
    assert np.allclose(np.triu(R), R)

def test_qr_householder_square_matrix():
    """
    Tests the function with a square matrix to ensure correct decomposition properties.
    """
    # Simple 2x2 matrix
    A = np.array([[3.0, 1.0], [1.0, 2.0]])
    Q, R = qr_householder(A)

    # Check reconstruction: Q @ R should equal A
    assert np.allclose(Q @ R, A)

    # Check orthogonality of Q
    assert np.allclose(Q @ Q.T, np.eye(2))
    assert np.allclose(Q.T @ Q, np.eye(2))

    # Check R is upper triangular
    assert np.allclose(np.triu(R), R)

def test_qr_householder_tall_matrix():
    """
    Tests the function with a tall matrix (m > n) where the number of reflections
    is limited by n.
    """
    # 3x2 matrix
    A = np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])
    Q, R = qr_householder(A)

    # Q should be 3x3 orthogonal, R should be 3x2 upper triangular
    assert Q.shape == (3, 3)
    assert R.shape == (3, 2)

    # Check reconstruction
    assert np.allclose(Q @ R, A)

    # Check orthogonality of Q
    assert np.allclose(Q @ Q.T, np.eye(3))

    # Check R is upper triangular
    assert np.allclose(np.triu(R), R)

def test_qr_householder_wide_matrix():
    """
    Tests the function with a wide matrix (m < n) where the number of reflections
    is limited by m.
    """
    # 2x3 matrix
    A = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
    Q, R = qr_householder(A)

    # Q should be 2x2 orthogonal, R should be 2x3 upper triangular
    assert Q.shape == (2, 2)
    assert R.shape == (2, 3)

    # Check reconstruction
    assert np.allclose(Q @ R, A)

    # Check orthogonality of Q
    assert np.allclose(Q @ Q.T, np.eye(2))

    # Check R is upper triangular
    assert np.allclose(np.triu(R), R)

def test_qr_householder_zero_matrix():
    """
    Tests the function with a zero matrix.
    """
    A = np.zeros((3, 3))
    Q, R = qr_householder(A)

    # Q should be identity (or close to it if numerical stability causes minor deviation,
    # but for zero input, it should be identity)
    assert np.allclose(Q, np.eye(3))
    # R should be zero
    assert np.allclose(R, np.zeros((3, 3)))

# --- New tests from Iteration 2 ---
import pytest
import numpy as np
from unittest.mock import patch
from source_module import qr_householder

def test_qr_householder_docstring_example():
    """Test the decomposition using the example provided in the docstring."""
    # FIX: This test verifies the primary example from the docstring, ensuring the core logic works for a general 3x3 matrix.
    A = np.array([[12, -51, 4], [6, 167, -68], [-4, 24, -41]], dtype=float)
    Q, R = qr_householder(A)

    # check that the decomposition is correct
    assert np.allclose(Q @ R, A)

    # check that Q is orthogonal
    assert np.allclose(Q @ Q.T, np.eye(A.shape[0]))
    assert np.allclose(Q.T @ Q, np.eye(A.shape[0]))

    # check that R is upper triangular
    assert np.allclose(np.triu(R), R)

def test_qr_householder_tall_matrix():
    """Test QR decomposition for a tall matrix (m > n)."""
    # FIX: The previous test failed. This tests a case where m > n (e.g., 4x2) to ensure the loop bounds and matrix padding handle the dimensions correctly.
    A = np.array([[1, 2], [3, 4], [5, 6], [7, 8]], dtype=float)
    Q, R = qr_householder(A)

    # R should be m x n (4x2) and upper triangular
    assert R.shape == (4, 2)
    assert np.allclose(np.triu(R), R)
    # Q should be m x m (4x4) and orthogonal
    assert Q.shape == (4, 4)
    assert np.allclose(Q @ Q.T, np.eye(4))
    # Check reconstruction Q@R = A (only the first n columns of R are relevant for reconstruction)
    assert np.allclose(Q @ R[:, :2], A[:, :2])

def test_qr_householder_wide_matrix():
    """Test QR decomposition for a wide matrix (m < n)."""
    # FIX: This tests a case where m < n (e.g., 2x4). The loop runs up to min(m, n) - 1, which is 1 iteration (k=0).
    A = np.array([[1, 2, 3, 4], [5, 6, 7, 8]], dtype=float)
    Q, R = qr_householder(A)

    # R should be m x n (2x4) and upper triangular
    assert R.shape == (2, 4)
    assert np.allclose(np.triu(R), R)
    # Q should be m x m (2x2) and orthogonal
    assert Q.shape == (2, 2)
    assert np.allclose(Q @ Q.T, np.eye(2))
    # Check reconstruction Q@R = A (only the first m rows of R are relevant for reconstruction)
    assert np.allclose(Q @ R, A)

def test_qr_householder_zero_matrix():
    """Test the edge case where the input matrix is all zeros."""
    # FIX: The previous test failed. A zero matrix should result in Q=I and R=0.
    A = np.zeros((3, 3), dtype=float)
    Q, R = qr_householder(A)

    # R should be zero matrix
    assert np.allclose(R, np.zeros((3, 3)))
    # Q should be identity matrix
    assert np.allclose(Q, np.eye(3))
    assert np.allclose(Q @ R, A)

def test_qr_householder_single_column():
    """Test the edge case where the matrix has only one column (n=1)."""
    # FIX: Test a matrix with only one column. t = min(m, 1) = 1. The loop range(t-1) is range(0), so the loop should not execute.
    A = np.array([[1], [2], [3]], dtype=float)
    Q, R = qr_householder(A)