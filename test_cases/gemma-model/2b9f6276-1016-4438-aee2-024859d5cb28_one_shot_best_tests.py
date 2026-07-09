from typing import Any
import pytest
import numpy as np
from source_module import is_hermitian, rayleigh_quotient

def test_is_hermitian_true_case():
    """Tests is_hermitian with a known Hermitian matrix."""
    A = np.array([
        [2, 2 + 1j, 4],
        [2 - 1j, 3, 1j],
        [4, -1j, 1]
    ])
    assert is_hermitian(A) is True

def test_is_hermitian_false_case():
    """Tests is_hermitian with a known non-Hermitian matrix."""
    A = np.array([
        [2, 2 + 1j, 4 + 1j],
        [2 - 1j, 3, 1j],
        [4, -1j, 1]
    ])
    assert is_hermitian(A) is False

def test_is_hermitian_real_symmetric():
    """Tests is_hermitian with a real symmetric matrix (which is Hermitian)."""
    A = np.array([
        [1, 2],
        [2, 3]
    ])
    assert is_hermitian(A) is True

def test_is_hermitian_complex_identity():
    """Tests is_hermitian with a diagonal matrix containing complex numbers."""
    A = np.array([
        [1 + 1j, 0],
        [0, 5 - 2j]
    ])
    assert is_hermitian(A) is True

def test_rayleigh_quotient_doctest_case():
    """Tests rayleigh_quotient using the matrix and vector from the doctest."""
    A = np.array([
        [1, 2, 4],
        [2, 3, -1],
        [4, -1, 1]
    ])
    v = np.array([
        [1],
        [2],
        [3]
    ])
    expected = np.array([[3.]])
    result = rayleigh_quotient(A, v)
    # Use np.testing.assert_array_equal for robust array comparison
    np.testing.assert_array_equal(result, expected)

def test_rayleigh_quotient_with_hermitian_matrix():
    """Tests rayleigh_quotient with the Hermitian matrix provided in tests()."""
    A = np.array([[2, 2 + 1j, 4], [2 - 1j, 3, 1j], [4, -1j, 1]])
    v = np.array([[1], [2], [3]])
    # The doctest implies the result should be array([[3.]]) for this specific case
    expected = np.array([[3.]])
    result = rayleigh_quotient(A, v)
    np.testing.assert_array_equal(result, expected)

def test_rayleigh_quotient_with_different_vector():
    """Tests rayleigh_quotient with a different vector."""
    A = np.array([
        [1, 2, 4],
        [2, 3, -1],
        [4, -1, 1]
    ])
    v_new = np.array([[1], [0], [0]])
    # v_star_dot = [1, 0, 0] . A = [1, 2, 4]
    # v_star_dot . v = 1 * 1 = 1
    # v_star . v = 1 * 1 = 1
    # Quotient = 1 / 1 = 1
    expected = np.array([[1.]])
    result = rayleigh_quotient(A, v_new)
    np.testing.assert_array_equal(result, expected)

def test_rayleigh_quotient_with_zero_vector():
    """Tests rayleigh_quotient when the vector v is the zero vector (should result in division by zero or NaN/Inf depending on numpy behavior)."""
    A = np.array([[1, 0], [0, 1]])
    v_zero = np.array([[0], [0]])
    # v_star_dot = 0
    # v_star_dot . v = 0
    #

# --- New tests from Iteration 2 ---
from typing import Any
import pytest
from unittest.mock import patch
from source_module import is_hermitian, rayleigh_quotient
import numpy as np

def test_is_hermitian_docstring_case():
    """
    FIX: Testing the first doctest case for is_hermitian to ensure correctness based on documentation.
    This covers the True case described in the docstring.
    """
    A = np.array([
        [2, 2 + 1j, 4],
        [2 - 1j, 3, 1j],
        [4, -1j, 1]
    ])
    assert is_hermitian(A) is True

def test_is_hermitian_docstring_false_case():
    """
    FIX: Testing the second doctest case for is_hermitian to ensure correctness based on documentation.
    This covers the False case described in the docstring.
    """
    A = np.array([
        [2, 2 + 1j, 4 + 1j],
        [2 - 1j, 3, 1j],
        [4, -1j, 1]
    ])
    assert is_hermitian(A) is False

def test_rayleigh_quotient_doctest_case():
    """
    FIX: Testing the doctest case for rayleigh_quotient to ensure the output matches the expected array.
    This covers the primary example provided in the docstring.
    """
    A = np.array([
        [1, 2, 4],
        [2, 3, -1],
        [4, -1, 1]
    ])
    v = np.array([
        [1],
        [2],
        [3]
    ])
    expected = np.array([[3.]])
    result = rayleigh_quotient(A, v)
    assert np.array_equal(result, expected)

def test_rayleigh_quotient_output_type():
    """
    FIX: Testing the return type of rayleigh_quotient. The function returns Any,
    but based on the doctest, it returns a numpy array.
    """
    A = np.array([[1, 0], [0, 1]])
    v = np.array([[1], [0]])
    result = rayleigh_quotient(A, v)
    # Tracing: v_star_dot = [1, 0] dot [[1, 0], [0, 1]] = [1, 0]. v_star_dot dot v = [1, 0] dot [1, 0]^T = 1.
    # v_star_dot = [1, 0]. v_star_dot dot v = 1.
    # v_star = [1, 0]. v_star dot v = 1.
    # Result should be 1/1 = 1.0, returned as array([[1.]])
    assert isinstance(result, np.ndarray)
    assert result.shape == (1, 1)
    assert result[0, 0] == 1.0

def test_rayleigh_quotient_with_different_vector():
    """
    FIX: Testing the case where a different vector v is used, ensuring the calculation holds.
    This covers the branch where v is not the specific vector from the doctest.
    """
    A = np.array([
        [1, 2, 4],
        [2, 3, -1],
        [4, -1, 1]
    ])
    v_new = np.array([
        [1],
        [0],
        [0]
    ])
    # v_star = [1, 0, 0]. v_star_dot = [1, 0, 0] dot A = [1, 2, 4].
    # v_star_dot dot v_new = [1, 2, 4] dot [1, 0, 0]^T = 1.
    # v_star dot v_new = [1, 0, 0] dot [1, 0, 0]^T = 1.
    # Result should be 1/1 = 1.0
    expected = np.array([[1.]])
    result = rayleigh_quotient(A, v_new)