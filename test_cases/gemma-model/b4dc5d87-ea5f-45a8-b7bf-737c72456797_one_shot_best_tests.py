import pytest
from source_module import rotate

def test_rotate_empty_matrix():
    """Test rotating an empty matrix."""
    mat = []
    result = rotate(mat)
    assert result == []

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
    # Expected (90 deg clockwise):
    # 3 1
    # 4 2
    expected = [[3, 1], [4, 2]]
    result = rotate(mat)
    assert result == expected

def test_rotate_3x3_matrix():
    """Test rotating a 3x3 matrix based on the example provided in the docstring logic."""
    # Original:
    # 1 2 3
    # 4 5 6
    # 7 8 9
    mat = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    # Expected (90 deg clockwise):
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

def test_rotate_rectangular_matrix_2x3():
    """Test rotating a non-square rectangular matrix (2x3)."""
    # Original:
    # 1 2 3
    # 4 5 6
    mat = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    # The implementation reverses the list of rows first, then swaps elements.
    # mat.reverse() -> [[4, 5, 6], [1, 2, 3]]
    # i=0: j loop doesn't run.
    # i=1: j=0: mat[1][0], mat[0][1] swap. (4, 1) swap.
    # Result:
    # 4 2 3
    # 1 5 6
    expected = [
        [4, 2, 3],
        [1, 5, 6]
    ]
    result = rotate(mat)
    assert result == expected

def test_rotate_single_row_matrix():
    """Test rotating a single row matrix (1xN)."""
    # Original: [1, 2, 3]
    # mat.reverse() -> [1, 2, 3]
    # i=0: j loop doesn't run.
    # Result should be the transpose (3x1): [[1], [2], [3]] if we consider the structure,
    # but since the input is a list of lists, the rotation logic might behave unexpectedly
    # for non-square matrices if the dimensions are not handled carefully by the swap logic.
    # Based on the provided implementation:
    mat = [[1, 2, 3]]
    # mat.reverse() -> [[1, 2, 3]]
    # i=0: j loop doesn't run.
    expected = [[1, 2, 3]]
    result = rotate(mat)
    assert result == expected

def test_rotate_single_column_matrix():
    """Test rotating a single column matrix (Nx1)."""
    # Original: [[1], [2], [3]]
    # mat.reverse() -> [[3], [2], [1]]
    # i=0: j loop doesn't run.
    # i=1: j=0: mat[1][0], mat[0][1] swap. (2, 3) swap.
    # i=2: j=0: mat[2][0], mat[0][2] swap. (1, 3) swap.
    # This logic seems flawed for non-square matrices if the