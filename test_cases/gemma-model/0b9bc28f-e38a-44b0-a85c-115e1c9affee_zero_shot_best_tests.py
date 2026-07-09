import pytest
from source_module import multiply, identity, matrix_exponentiation

def test_multiply_2x2_matrices():
    """Test matrix multiplication for two 2x2 matrices."""
    matA = [[1, 2], [3, 4]]
    matB = [[5, 6], [7, 8]]
    # Expected result:
    # C[0][0] = 1*5 + 2*7 = 5 + 14 = 19
    # C[0][1] = 1*6 + 2*8 = 6 + 16 = 22
    # C[1][0] = 3*5 + 4*7 = 15 + 28 = 43
    # C[1][1] = 3*6 + 4*8 = 18 + 32 = 50
    expected = [[19, 22], [43, 50]]
    result = multiply(matA, matB)
    assert result == expected

def test_multiply_3x3_matrices():
    """Test matrix multiplication for two 3x3 matrices."""
    matA = [[1, 0, 2], [3, 1, 0], [0, 4, 1]]
    matB = [[1, 2, 0], [0, 1, 3], [1, 0, 1]]
    # Expected result calculation:
    # C[0][0] = 1*1 + 0*0 + 2*1 = 3
    # C[0][1] = 1*2 + 0*1 + 2*0 = 2
    # C[0][2] = 1*0 + 0*3 + 2*1 = 2
    # C[1][0] = 3*1 + 1*0 + 0*1 = 3
    # C[1][1] = 3*2 + 1*1 + 0*0 = 7
    # C[1][2] = 3*0 + 1*3 + 0*1 = 3
    # C[2][0] = 0*1 + 4*0 + 1*1 = 1
    # C[2][1] = 0*2 + 4*1 + 1*0 = 4
    # C[2][2] = 0*0 + 4*3 + 1*1 = 13
    expected = [[3, 2, 2], [3, 7, 3], [1, 4, 13]]
    result = multiply(matA, matB)
    assert result == expected

def test_multiply_identity_multiplication():
    """Test multiplication by identity matrix."""
    matA = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    n = 3
    I = identity(n)
    # A * I should equal A
    result = multiply(matA, I)
    assert result == matA

def test_multiply_identity_multiplication_reverse():
    """Test multiplication by identity matrix on the right."""
    matA = [[1, 2], [3, 4]]
    n = 2
    I = identity(n)
    # I * A should equal A
    result = multiply(I, matA)
    assert result == matA

def test_identity_3x3():
    """Test identity matrix creation for size 3."""
    n = 3
    expected = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    result = identity(n)
    assert result == expected

def test_identity_1x1():
    """Test identity matrix creation for size 1."""
    n = 1
    expected = [[1]]
    result = identity(n)
    assert result == expected

def test_identity_4x4():
    """Test identity matrix creation for size 4."""
    n = 4
    expected = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    result = identity(n)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import multiply, identity, matrix_exponentiation

def test_multiply_edge_case_empty_matrices():
    """
    FIX: Test the multiplication function with empty matrices, although the current
    implementation assumes square matrices of size n x n where n > 0 based on len(matA).
    We test the case where n=0 might be implicitly handled or cause an error.
    Since len(matA) determines n, an empty list [] results in n=0.
    """
    # Test case: matA = [], matB = []
    matA = []
    matB = []
    # Based on the code: n = len(matA) = 0. matC = [[0 for i in range(0)] for j in range(0)] which is [[]] or similar structure.
    # Let's trace: n=0. matC = [[] for j in range(0)] -> matC = []
    expected = []
    assert multiply(matA, matB) == expected

def test_multiply_3x3_matrices_coverage_check():
    """
    FIX: This test ensures coverage for the main O(n^3) multiplication loop structure,
    specifically covering the inner loop (k) and the accumulation (matC[i][j] += ...).
    We use a known result for a 3x3 multiplication.
    """
    matA = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    matB = [
        [9, 8, 7],
        [6, 5, 4],
        [3, 2, 1]
    ]
    # Expected result calculation:
    # C[0][0] = 1*9 + 2*6 + 3*3 = 9 + 12 + 9 = 30
    # C[0][1] = 1*8 + 2*5 + 3*2 = 8 + 10 + 6 = 24
    # C[0][2] = 1*7 + 2*4 + 3*1 = 7 + 8 + 3 = 18
    # ... (Full calculation omitted for brevity, trusting the logic covers the loops)
    expected = [
        [30, 24, 18],
        [84, 69, 54],
        [138, 114, 90]
    ]
    assert multiply(matA, matB) == expected

def test_multiply_identity_multiplication():
    """
    FIX: This test ensures coverage for the case where one matrix is the identity matrix,
    testing the multiplication logic thoroughly.
    """
    n = 3
    matA = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    identity_mat = identity(n)
    # A * I should equal A
    result = multiply(matA, identity_mat)
    assert result == matA

def test_multiply_identity_multiplication_reverse():
    """
    FIX: This test ensures coverage for the case where the second matrix is the identity matrix,
    testing the multiplication logic thoroughly.
    """
    n = 4
    matA = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16]
    ]
    identity_mat = identity(n)
    # A * I should equal A
    result = multiply(matA, identity_mat)
    assert result == matA

def test_identity_1x1():
    """
    FIX: This test covers the base case for identity matrix generation (n=1).
    """
    n = 1
    expected = [[1]]
    assert identity(n) == expected

def test_identity_4x4():
    """
    FIX: This test covers a larger identity matrix generation case (n=4).
    """
    n = 4