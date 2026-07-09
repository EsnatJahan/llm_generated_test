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

def test_is_hermitian_real_symmetric_case():
    """Tests is_hermitian with a real symmetric matrix (which is Hermitian)."""
    A = np.array([
        [1, 2],
        [2, 3]
    ])
    assert is_hermitian(A) is True

def test_is_hermitian_complex_identity_case():
    """Tests is_hermitian with a diagonal matrix containing complex numbers."""
    A = np.array([
        [1 + 1j, 0],
        [0, 2 - 2j]
    ])
    assert is_hermitian(A) is True

def test_rayleigh_quotient_from_doctest_example():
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
    # We compare the array structure and values, allowing for potential float precision issues
    assert np.array_equal(result, expected)

def test_rayleigh_quotient_with_real_inputs():
    """Tests rayleigh_quotient with real inputs where the result should be a scalar."""
    # A = [[1, 2, 4], [2, 3, -1], [4, -1, 1]] (Hermitian)
    # v = [[1], [2], [3]]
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
    # Expected result is 3.0
    result = rayleigh_quotient(A, v)
    # The function returns an array([[3.]]) based on the doctest, so we check that structure
    assert np.array_equal(result, np.array([[3.]]))

def test_rayleigh_quotient_with_different_vector():
    """Tests rayleigh_quotient with a different vector v."""
    A = np.array([
        [1, 2, 4],
        [2, 3, -1],
        [4, -1, 1]
    ])
    # New vector v' = [1, 0, 0]^T
    v_prime = np.array([
        [1],
        [0],
        [0]
    ])
    # Rayleigh quotient should be A[0,0] / 1 = 1 / 1 = 1
    expected = np.array([[1.]])
    result = rayleigh_quotient(A, v_prime)
    assert np.array_equal(result, expected)

def test_rayleigh_quotient_with_complex_inputs():
    """Tests rayleigh_quotient with complex matrix A and vector v."""
    # A = [[2, 2+1j, 4], [2-1j, 3, 1j], [4, -1j, 1

# --- New tests from Iteration 2 ---
from typing import Any
import pytest
from unittest.mock import patch
from source_module import is_hermitian, rayleigh_quotient
import numpy as np

def test_is_hermitian_doctest_true_case():
    """
    Test is_hermitian with the first example from the docstring, expecting True.
    This covers the successful path for a Hermitian matrix.
    """
    # FIX: Testing the first doctest example for is_hermitian.
    A = np.array([
        [2, 2 + 1j, 4],
        [2 - 1j, 3, 1j],
        [4, -1j, 1]
    ])
    assert is_hermitian(A) is True

def test_is_hermitian_doctest_false_case():
    """
    Test is_hermitian with the second example from the docstring, expecting False.
    This covers the failure path for a non-Hermitian matrix.
    """
    # FIX: Testing the second doctest example for is_hermitian.
    A = np.array([
        [2, 2 + 1j, 4 + 1j],
        [2 - 1j, 3, 1j],
        [4, -1j, 1]
    ])
    assert is_hermitian(A) is False

def test_is_hermitian_real_symmetric_case():
    """
    Test is_hermitian with a real symmetric matrix, expecting True.
    This covers a simple, well-behaved case.
    """
    # FIX: Adding a test case for a real symmetric matrix to ensure correctness.
    A = np.array([
        [1, 2],
        [2, 3]
    ])
    assert is_hermitian(A) is True

def test_is_hermitian_complex_identity_case():
    """
    Test is_hermitian with a complex identity-like matrix, expecting False.
    This targets the specific failure case mentioned in the previous run report.
    """
    # FIX: Testing a matrix that is not Hermitian to ensure the False branch is hit correctly.
    A = np.array([
        [1, 1j],
        [0, 1]
    ])
    assert is_hermitian(A) is False

def test_rayleigh_quotient_from_doctest_example():
    """
    Test rayleigh_quotient using the example provided in the docstring, expecting array([[3.]]).
    This covers the primary successful path for the Rayleigh quotient calculation.
    """
    # FIX: Testing the primary doctest example for rayleigh_quotient.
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

def test_rayleigh_quotient_with_real_inputs():
    """
    Test rayleigh_quotient with real inputs, ensuring the calculation is correct.
    This covers the path where inputs are purely real.
    """
    # FIX: Testing rayleigh_quotient with purely real inputs.
    A = np.array([
        [1, 2],
        [2, 1]
    ])
    v = np.array([
        [1],
        [1]
    ])
    # v_star = v.conjugate().T = v.T = [[1], [1]]
    # v_star_dot = v_star.dot(A) = [[1, 2], [2, 1]]
    # v_star_dot.dot(v) = [1*1 + 2*1, 2*1 + 1*1] = [3, 3]
    # v_star_dot.dot(v) = 3 + 3 = 6
    # v_star.dot(v) = 1*1 + 1*1 = 2
    # Quotient = 6 / 2 = 3.0
    expected = 3.0
    result = rayleigh_