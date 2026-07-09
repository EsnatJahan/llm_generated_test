import pytest
from source_module import rotate

def test_rotate_empty_matrix():
    """Test rotating an empty matrix."""
    mat = []
    expected = []
    result = rotate(mat)
    assert result == expected

def test_rotate_1x1_matrix():
    """Test rotating a 1x1 matrix."""
    mat = [[1]]
    expected = [[1]]
    result = rotate(mat)
    assert result == expected

def test_rotate_2x2_matrix():
    """Test rotating a 2x2 matrix."""
    # Original:
    # 1 2
    # 3 4
    mat = [[1, 2], [3, 4]]
    # Expected after rotation (90 deg clockwise):
    # 3 1
    # 4 2
    expected = [[3, 1], [4, 2]]
    result = rotate(mat)
    assert result == expected

def test_rotate_3x3_matrix_example():
    """Test rotating a 3x3 matrix based on the provided example logic."""
    # Original:
    # 1 2 3
    # 4 5 6
    # 7 8 9
    mat = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    # Expected after rotation (90 deg clockwise):
    # 7 4 1
    # 8 5 2
    # 9 6 3
    expected = [
        [7, 4, 1],
        [8, 5, 2],
        [9, 6, 3]
    ]
    result = rotate(mat)
    assert result == expected

def test_rotate_matrix_with_duplicates():
    """Test rotating a matrix containing duplicate values."""
    # Original:
    # 1 1
    # 2 2
    mat = [[1, 1], [2, 2]]
    # Expected after rotation (90 deg clockwise):
    # 2 1
    # 2 1
    expected = [[2, 1], [2, 1]]
    result = rotate(mat)
    assert result == expected

def test_rotate_matrix_with_zeros():
    """Test rotating a matrix containing zeros."""
    # Original:
    # 0 1
    # 0 0
    mat = [[0, 1], [0, 0]]
    # Expected after rotation (90 deg clockwise):
    # 0 0
    # 1 0
    expected = [[0, 0], [1, 0]]
    result = rotate(mat)
    assert result == expected

def test_rotate_non_square_matrix_2x3():
    """
    Test rotating a non-square matrix (2x3).
    Note: The implementation relies on mat.reverse() which reverses the list of rows.
    The subsequent swap logic assumes a square matrix structure for indices i and j.
    We test based on how the provided code handles it.
    """
    # Original:
    # 1 2 3
    # 4 5 6
    mat = [[1, 2, 3], [4, 5, 6]]
    # len(mat) is 2.
    # mat.reverse() -> [[4, 5, 6], [1, 2, 3]]
    # i=0: inner loop range(0) -> no swap
    # i=1: inner loop j=0: mat[1][0], mat[0][1] = mat[0][1], mat[1][0]
    # mat[1][0] (4) <-> mat[0][1] (5)
    # Result: [[4, 5, 6], [5, 2, 3]] (This is based on the implementation logic)
    expected = [[4, 5, 6], [5, 2, 3]]
    result = rotate(mat)
    assert result == expected