import pytest
import fractions
from source_module import invert_matrix, get_determinant, get_matrix_of_minors, get_minor, transpose_and_multiply, array_is_matrix

def test_array_is_matrix_valid():
    """Test array_is_matrix with a valid square matrix."""
    matrix = [[1, 2], [3, 4]]
    assert array_is_matrix(matrix) is True

def test_array_is_matrix_empty():
    """Test array_is_matrix with an empty list."""
    assert array_is_matrix([]) is False

def test_array_is_matrix_jagged():
    """Test array_is_matrix with a jagged array (not a matrix)."""
    matrix = [[1, 2], [3]]
    assert array_is_matrix(matrix) is False

def test_array_is_matrix_1x1():
    """Test array_is_matrix with a 1x1 matrix."""
    matrix = [[5]]
    assert array_is_matrix(matrix) is True

def test_get_minor_2x2():
    """Test get_minor for a 2x2 matrix."""
    matrix = [[1, 2], [3, 4]]
    # Minor of m[0][0] (exclude row 0, col 0) -> [[4]]
    assert get_minor(matrix, 0, 0) == [[4]]
    # Minor of m[0][1] (exclude row 0, col 1) -> [[3]]
    assert get_minor(matrix, 0, 1) == [[3]]
    # Minor of m[1][0] (exclude row 1, col 0) -> [[2]]
    assert get_minor(matrix, 1, 0) == [[2]]
    # Minor of m[1][1] (exclude row 1, col 1) -> [[1]]
    assert get_minor(matrix, 1, 1) == [[1]]

def test_get_minor_3x3():
    """Test get_minor for a 3x3 matrix."""
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    # Minor of m[0][0] (exclude row 0, col 0)
    expected = [[5, 6], [8, 9]]
    assert get_minor(matrix, 0, 0) == expected

def test_get_determinant_2x2_simple():
    """Test get_determinant for a 2x2 matrix."""
    matrix = [[4, 6], [3, 8]]
    # Det = (4*8) - (6*3) = 32 - 18 = 14
    assert get_determinant(matrix) == 14

def test_get_determinant_3x3_recursive():
    """Test get_determinant for a 3x3 matrix."""
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    # Det = 1*(5*9 - 6*8) - 2*(4*9 - 6*7) + 3*(4*8 - 5*7)
    # Det = 1*(45 - 48) - 2*(36 - 42) + 3*(32 - 35)
    # Det = 1*(-3) - 2*(-6) + 3*(-3)
    # Det = -3 + 12 - 9 = 0
    assert get_determinant(matrix) == 0

def test_get_determinant_1x1_edge_case():
    """Test get_determinant for a 1x1 matrix (though logic assumes n>=2 for recursion base case)."""
    matrix = [[10]]
    # The function definition handles n=2 explicitly, and for n>2 it recurses.
    # For n=1, the loop runs for i=0, det += sign * m[0][0] * get_determinant(get_minor(m, 0, 0)).
    # get_minor returns []. get_determinant([]) will likely fail or return 0 depending on implementation details not fully specified for empty matrix.
    # Based on the provided code

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import invert_matrix, get_determinant, get_matrix_of_minors, get_minor, transpose_and_multiply, array_is_matrix

# FIX: Test the error handling for non-matrix input.
def test_invert_matrix_invalid_input():
    """Test invert_matrix returns [[-1]] when input is not a matrix."""
    # FIX: Test case for non-matrix input (e.g., a list of lists where rows have different lengths)
    result = invert_matrix([[1, 2], [3]])
    assert result == [[-1]]

# FIX: Test the error handling for non-square matrix input.
def test_invert_matrix_non_square():
    """Test invert_matrix returns [[-2]] when the matrix is not square."""
    # FIX: Test case for a non-square matrix (2x3)
    result = invert_matrix([[1, 2, 3], [4, 5, 6]])
    assert result == [[-2]]

# FIX: Test the error handling for 1x1 matrix (should return [-3]).
def test_invert_matrix_1x1():
    """Test invert_matrix returns [[-3]] for a 1x1 matrix."""
    # FIX: Test the boundary condition for matrix size < 2.
    result = invert_matrix([[5]])
    assert result == [[-3]]

# FIX: Test the error handling for singular matrix (determinant = 0).
def test_invert_matrix_singular():
    """Test invert_matrix returns [[-4]] when the matrix is singular (determinant is 0)."""
    # FIX: Test a singular 2x2 matrix: [[1, 2], [2, 4]] (det = 1*4 - 2*2 = 0)
    result = invert_matrix([[1, 2], [2, 4]])
    assert result == [[-4]]

# FIX: Test the 2x2 specific inversion logic path.
def test_invert_matrix_2x2_case():
    """Test the specific 2x2 inversion logic path in invert_matrix."""
    # FIX: Test the 2x2 case explicitly.
    # Matrix A = [[4, 7], [2, 6]]. Det = 4*6 - 7*2 = 24 - 14 = 10. Multiplier = 1/10.
    # Inverted[0][0] = 1/10 * 6 = 0.6
    # Inverted[1][1] = 1/10 * 4 = 0.4
    # Inverted[0][1] = -1 * 7 * 1/10 = -0.7
    # Inverted[1][0] = -1 * 2 * 1/10 = -0.2
    m = [[4, 7], [2, 6]]
    result = invert_matrix(m)
    
    # Since fractions.Fraction is used, we expect float results if the division results in floats, 
    # but the implementation uses standard division for the multiplier calculation.
    # Let's check the expected structure based on the code:
    # multiplier = 1 / 10
    # inverted = [[1/10, 1/10], [1/10, 1/10]]
    # inverted[0][1] = (1/10) * -1 * 7 = -0.7
    # inverted[1][0] = (1/10) * -1 * 2 = -0.2
    # inverted[0][0] = (1/10) * 6 = 0.6
    # inverted[1][1] = (1/10) * 4 = 0.4
    
    expected = [[0.6, -0.7], [-0.2, 0.4]]
    assert all(abs(r - e) < 1e-9 for r, e in zip(result[0], expected[0]))
    assert all(abs(r - e) < 1e-9 for r, e in zip(result[1], expected[1]))


# FIX: Test the general path for N x N matrix inversion (N > 2).