import pytest
import numpy as np
from source_module import qr_householder

def test_qr_householder_example_3x3():
    """Tests the qr_householder function with the specific 3x3 example provided in the docstring."""
    A = np.array([[12, -51, 4], [6, 167, -68], [-4, 24, -41]], dtype=float)
    Q, R = qr_householder(A)

    # Check that the decomposition is correct: Q @ R should approximate A
    assert np.allclose(Q @ R, A)

    # Check that Q is orthogonal: Q @ Q.T should be the identity matrix
    assert np.allclose(Q @ Q.T, np.eye(A.shape[0]))

    # Check that Q is orthogonal (transpose check): Q.T @ Q should be the identity matrix
    assert np.allclose(Q.T @ Q, np.eye(A.shape[0]))

    # Check that R is upper triangular
    assert np.allclose(np.triu(R), R)

def test_qr_householder_rectangular_matrix_m_greater_than_n():
    """Tests QR decomposition for a tall matrix (m > n)."""
    # A is 4x2
    A = np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0], [7.0, 8.0]], dtype=float)
    Q, R = qr_householder(A)

    # Q should be 4x4 orthogonal
    assert Q.shape == (4, 4)
    # R should be 4x2 upper triangular
    assert R.shape == (4, 2)
    # Check reconstruction
    assert np.allclose(Q @ R, A)
    # Check Q orthogonality
    assert np.allclose(Q @ Q.T, np.eye(4))
    # Check R upper triangularity
    assert np.allclose(np.triu(R), R)

def test_qr_householder_rectangular_matrix_m_less_than_n():
    """Tests QR decomposition for a wide matrix (m < n)."""
    # A is 2x4
    A = np.array([[1.0, 2.0, 3.0, 4.0], [5.0, 6.0, 7.0, 8.0]], dtype=float)
    Q, R = qr_householder(A)

    # Q should be 2x2 orthogonal
    assert Q.shape == (2, 2)
    # R should be 2x4 upper triangular
    assert R.shape == (2, 4)
    # Check reconstruction
    assert np.allclose(Q @ R, A)
    # Check Q orthogonality
    assert np.allclose(Q @ Q.T, np.eye(2))
    # Check R upper triangularity
    assert np.allclose(np.triu(R), R)

def test_qr_householder_square_matrix():
    """Tests QR decomposition for a square matrix."""
    # A is 3x3
    A = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0], [7.0, 8.0, 9.0]], dtype=float)
    Q, R = qr_householder(A)

    # Q should be 3x3 orthogonal
    assert Q.shape == (3, 3)
    # R should be 3x3 upper triangular
    assert R.shape == (3, 3)
    # Check reconstruction
    assert np.allclose(Q @ R, A)
    # Check Q orthogonality
    assert np.allclose(Q @ Q.T, np.eye(3))
    # Check R upper triangularity
    assert np.allclose(np.triu(R), R)

def test_qr_householder_identity_matrix():
    """Tests QR decomposition when the input matrix is the identity matrix."""
    A = np.eye(3)
    Q, R = qr_householder(A)

    # For identity matrix, Q should be identity and R should be identity
    assert np.allclose(Q, np.eye(3))

# --- New tests from Iteration 2 ---
import pytest
import numpy as np
from unittest.mock import patch
from source_module import qr_householder

def test_qr_householder_docstring_example():
    """
    Test the primary example provided in the docstring to ensure the decomposition
    is mathematically correct according to the expected results.
    """
    # FIX: This test verifies the core functionality using the provided doctest example.
    A = np.array([[12, -51, 4], [6, 167, -68], [-4, 24, -41]], dtype=float)
    Q, R = qr_householder(A)

    # check that the decomposition is correct
    assert np.allclose(Q @ R, A)

    # check that Q is orthogonal
    assert np.allclose(Q @ Q.T, np.eye(A.shape[0]))
    assert np.allclose(Q.T @ Q, np.eye(A.shape[0]))

    # check that R is upper triangular
    assert np.allclose(np.triu(R), R)

def test_qr_householder_identity_matrix():
    """
    Test the edge case where the input matrix is the identity matrix.
    The result Q should be identity and R should be identity.
    """
    # FIX: The previous test failed. For an identity matrix, the process should yield Q=I and R=I.
    A = np.eye(3)
    Q, R = qr_householder(A)

    assert np.allclose(Q, np.eye(3))
    assert np.allclose(R, np.eye(3))
    assert np.allclose(Q @ R, A)

def test_qr_householder_rectangular_m_greater_than_n():
    """
    Test a rectangular matrix where the number of rows (m) is greater than the number of columns (n).
    The resulting Q should be (m, m) and R should be (m, n).
    """
    # FIX: This test addresses the failure in test_qr_householder_rectangular_matrix_m_greater_than_n.
    # We use a 4x2 matrix.
    A = np.array([[1.0, 2.0],
                  [3.0, 4.0],
                  [5.0, 6.0],
                  [7.0, 8.0]], dtype=float)
    Q, R = qr_householder(A)

    # Check shapes: Q should be (4, 4), R should be (4, 2)
    assert Q.shape == (4, 4)
    assert R.shape == (4, 2)

    # Check decomposition property
    assert np.allclose(Q @ R, A)

    # Check Q orthogonality
    assert np.allclose(Q @ Q.T, np.eye(4))

    # Check R upper triangularity
    assert np.allclose(np.triu(R), R)

def test_qr_householder_rectangular_m_less_than_n():
    """
    Test a rectangular matrix where the number of rows (m) is less than the number of columns (n).
    The resulting Q should be (m, m) and R should be (m, n).
    """
    # This test was previously passing, but we re-verify with a different structure.
    # We use a 2x4 matrix.
    A = np.array([[1.0, 2.0, 3.0, 4.0],
                  [5.0, 6.0, 7.0, 8.0]], dtype=float)
    Q, R = qr_householder(A)

    # Check shapes: Q should be (2, 2), R should be (2, 4)
    assert Q.shape == (2, 2)
    assert R.shape == (2, 4)

    # Check decomposition property
    assert np.allclose(Q @ R, A)

    # Check Q orthogonality
    assert np.allclose(Q @ Q.T, np.eye(2))

    # Check R upper triangularity
    assert np.allclose(np.triu(R), R)