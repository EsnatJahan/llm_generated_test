import pytest
from source_module import multiply, identity, matrix_exponentiation

def test_multiply_2x2_matrices():
    """Tests matrix multiplication for two 2x2 matrices."""
    matA = [[1, 2], [3, 4]]
    matB = [[5, 6], [7, 8]]
    # Expected result:
    # [[1*5 + 2*7, 1*6 + 2*8],
    #  [3*5 + 4*7, 3*6 + 4*8]]
    # [[5 + 14, 6 + 16],
    #  [15 + 28, 18 + 32]]
    # [[19, 22], [43, 50]]
    expected = [[19, 22], [43, 50]]
    result = multiply(matA, matB)
    assert result == expected

def test_multiply_identity_matrix():
    """Tests multiplication of a matrix by the identity matrix."""
    matA = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    n = 3
    I = identity(n)
    # A * I should equal A
    result = multiply(matA, I)
    assert result == matA

def test_multiply_different_sizes_not_supported_by_logic():
    """
    Tests multiplication where matrices are not square or dimensions mismatch implicitly.
    The implementation relies on len(matA) == len(matB) == n.
    We test the case where dimensions are different to see how the code handles it (it will fail if lengths differ).
    """
    matA = [[1, 2]]  # 1x2
    matB = [[3], [4]] # 2x1
    with pytest.raises(IndexError):
        # The loop structure relies on len(matA) == len(matB) == n
        multiply(matA, matB)

def test_multiply_1x1_matrices():
    """Tests matrix multiplication for 1x1 matrices."""
    matA = [[5]]
    matB = [[10]]
    expected = [[50]]
    result = multiply(matA, matB)
    assert result == expected

def test_identity_matrix_size_3():
    """Tests the identity matrix function for size 3."""
    n = 3
    expected = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    result = identity(n)
    assert result == expected

def test_identity_matrix_size_1():
    """Tests the identity matrix function for size 1."""
    n = 1
    expected = [[1]]
    result = identity(n)
    assert result == expected

def test_identity_matrix_size_0():
    """Tests the identity matrix function for size 0 (edge case)."""
    n = 0
    expected = []
    result = identity(n)
    assert result == expected

def test_matrix_exponentiation_power_zero():
    """Tests matrix exponentiation where n=0, should return Identity matrix."""
    mat = [[1, 2], [3, 4]]
    n = 0
    expected = identity(2)
    result = matrix_exponentiation(mat, n)
    assert result == expected

def test_matrix_exponentiation_power_one():
    """Tests matrix exponentiation where n=1, should return the original matrix."""
    mat = [[1, 2], [3, 4]]
    n = 1
    expected = mat
    result = matrix_exponentiation(mat, n)
    assert result == expected

def test_matrix_exponentiation_power_two():
    """Tests matrix exponentiation where n=2 (using repeated squaring logic)."""
    mat = [[1, 1], [1, 0]] # Example matrix
    n = 2
    # mat^2 = [[2, 1], [1, 1]]
    expected = [[2, 1], [1, 1]]
    result = matrix_exponentiation(mat, n)
    assert result == expected

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import multiply, identity, matrix_exponentiation

def test_multiply_2x2_matrices():
    """Test matrix multiplication for two standard 2x2 matrices."""
    matA = [[1, 2], [3, 4]]
    matB = [[5, 6], [7, 8]]
    # Expected result:
    # C[0][0] = 1*5 + 2*7 = 5 + 14 = 19
    # C[0][1] = 1*6 + 2*8 = 6 + 16 = 22
    # C[1][0] = 3*5 + 4*7 = 15 + 28 = 43
    # C[1][1] = 3*6 + 4*8 = 18 + 32 = 50
    expected = [[19, 22], [43, 50]]
    assert multiply(matA, matB) == expected

def test_multiply_identity_matrix():
    """Test multiplying a matrix by an identity matrix (A * I = A)."""
    matA = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    n = 3
    I = identity(n)
    # Expected result should be matA
    assert multiply(matA, I) == matA
    assert multiply(I, matA) == matA

def test_multiply_1x1_matrices():
    """Test matrix multiplication for 1x1 matrices."""
    matA = [[5]]
    matB = [[10]]
    expected = [[50]]
    assert multiply(matA, matB) == expected

def test_identity_matrix_size_3():
    """Test identity matrix generation for size 3."""
    n = 3
    expected = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    assert identity(n) == expected

def test_identity_matrix_size_1():
    """Test identity matrix generation for size 1."""
    n = 1
    expected = [[1]]
    assert identity(n) == expected

def test_identity_matrix_size_0():
    """Test identity matrix generation for size 0 (edge case)."""
    n = 0
    expected = []
    assert identity(n) == expected

def test_multiply_different_sizes_not_supported_by_logic():
    """
    FIX: This test likely failed because the logic assumes square matrices.
    We test the behavior when dimensions are mismatched (e.g., A is 2x3, B is 3x2).
    Since the implementation relies on len(matA) for n, if matA is 2x3, n=2.
    The inner loop k will fail if matB is not compatible.
    We test a case where dimensions are incompatible based on the implementation's assumption.
    """
    matA = [[1, 2, 3], [4, 5, 6]]  # 2x3
    matB = [[1, 2], [3, 4], [5, 6]] # 3x2
    # The implementation sets n = len(matA) = 2.
    # The inner loop k runs up to n-1 (0, 1).
    # matA[0][k] * matB[k][j] will access matB[2][j] if k=2, which is out of bounds for matB rows (size 3).
    # Wait, the loop is for k in range(n), so k=0, 1.
    # matA[0][0]*matB[0][0] + matA[0][1]*matB[1][0]
    # matA[1][0]*matB[0][0] + matA[1][1]*matB[1][0]
    # This will execute without crashing if matB has at least n rows.
    # However, matrix multiplication requires matA columns == matB rows.
    # Since the function doesn't explicitly check this, we test what happens based on n=len(matA).
    # For matA (2x3), n=2. matB must have 2 rows for the inner