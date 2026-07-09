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
    matrix = [[1, 2, 3], [4, 5]]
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

def test_get_determinant_2x2_positive():
    """Test get_determinant for a 2x2 matrix with a positive determinant."""
    matrix = [[4, 6], [3, 8]]
    # Det = (4*8) - (6*3) = 32 - 18 = 14
    assert get_determinant(matrix) == 14

def test_get_determinant_2x2_negative():
    """Test get_determinant for a 2x2 matrix with a negative determinant."""
    matrix = [[4, 6], [3, 8]]
    # Det = (4*8) - (6*3) = 14 (Wait, let's use a matrix that yields negative)
    matrix_neg = [[1, 2], [4, 3]]
    # Det = (1*3) - (2*4) = 3 - 8 = -5
    assert get_determinant(matrix_neg) == -5

def test_get_determinant_3x3():
    """Test get_determinant for a 3x3 matrix."""
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    # Determinant calculation for [[1, 2, 3], [4, 5, 6], [7, 8, 9]] is 0
    assert get_determinant(matrix) == 0

def test_get_matrix_of_minors_2x2():
    """Test get_matrix_of_minors for a 2x2 matrix."""
    matrix = [[1, 2], [3, 4]]
    # Minor(0,0) = det([[4]]) = 4. (0+0)%2=0 -> sign=1. Result: 4
    # Minor(