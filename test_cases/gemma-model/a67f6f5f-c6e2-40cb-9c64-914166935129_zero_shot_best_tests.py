from __future__ import annotations
import pytest
from source_module import make_matrix, rotate_90, rotate_180, rotate_270, transpose, reverse_row, reverse_column, print_matrix

def test_make_matrix_default_size():
    """Tests make_matrix with default row_size=4."""
    expected = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    assert make_matrix() == expected

def test_make_matrix_size_one():
    """Tests make_matrix with row_size=1."""
    expected = [[1]]
    assert make_matrix(1) == expected

def test_make_matrix_negative_size():
    """Tests make_matrix with negative row_size (-2). abs(-2) is 2."""
    expected = [[1, 2], [3, 4]]
    assert make_matrix(-2) == expected

def test_make_matrix_size_three():
    """Tests make_matrix with row_size=3."""
    expected = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert make_matrix(3) == expected

def test_make_matrix_size_four_equality():
    """Tests that make_matrix() is equal to make_matrix(4)."""
    assert make_matrix() == make_matrix(4)

def test_transpose_basic():
    """Tests the transpose function on a standard matrix."""
    matrix = [[1, 2, 3], [4, 5, 6]]
    expected = [[1, 4], [2, 5], [3, 6]]
    result = transpose(matrix)
    assert result == expected

def test_transpose_square_matrix():
    """Tests the transpose function on a square matrix."""
    matrix = [[1, 2], [3, 4]]
    expected = [[1, 3], [2, 4]]
    result = transpose(matrix)
    assert result == expected

def test_transpose_empty_matrix():
    """Tests the transpose function on an empty matrix (should handle zip(*[]) gracefully)."""
    matrix = []
    expected = []
    result = transpose(matrix)
    assert result == expected

def test_reverse_row_basic():
    """Tests the reverse_row function on a matrix."""
    matrix = [[1, 2, 3], [4, 5, 6]]
    expected = [[3, 2, 1], [6, 5, 4]]
    result = reverse_row(matrix)
    assert result == expected

def test_reverse_row_single_row():
    """Tests reverse_row on a single-row matrix."""
    matrix = [[1, 2, 3]]
    expected = [[3, 2, 1]]
    result = reverse_row(matrix)
    assert result == expected

def test_reverse_column_basic():
    """Tests the reverse_column function on a matrix."""
    matrix = [[1, 2, 3], [4, 5, 6]]
    expected = [[3, 2, 1], [6, 5, 4]]
    result = reverse_column(matrix)
    assert result == expected

def test_reverse_column_single_column():
    """Tests reverse_column on a matrix with one column."""
    matrix = [[1], [2], [3]]
    expected = [[1], [2], [3]] # Reversing a single element list [x] results in [x]
    result = reverse_column(matrix)
    assert result == expected

def test_rotate_90_standard():
    """Tests rotate_90 on the default 4x4 matrix."""
    matrix = make_matrix()
    expected = [[4, 8, 12, 16], [3, 7, 11, 15], [2, 6, 10, 14], [1, 5, 9, 13]]
    result = rotate_90(matrix)
    assert result == expected

def test_rotate_90_small_matrix():
    """Tests rotate_90 on a 1x1 matrix."""
    matrix = make

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import make_matrix, rotate_90, rotate_180, rotate_270, transpose, reverse_row, reverse_column, print_matrix

def test_make_matrix_row_size_zero_or_negative():
    """
    FIX: Test the behavior of make_matrix when row_size is 0 or negative, ensuring abs(row_size) or 4 logic is covered.
    This covers the branch where row_size is negative, leading to abs(row_size) = 2, and the resulting matrix size.
    """
    # Based on doctest: make_matrix(-2) -> [[1, 2], [3, 4]] (row_size becomes 2)
    expected = [[1, 2], [3, 4]]
    result = make_matrix(-2)
    assert result == expected

def test_rotate_90_correctness():
    """
    Test rotate_90 using the default matrix size (4x4) and verify against the known expected output from doctests.
    """
    # FIX: Explicitly test the main rotation function with the default matrix to ensure coverage on the main path.
    matrix = make_matrix()
    expected = [[4, 8, 12, 16], [3, 7, 11, 15], [2, 6, 10, 14], [1, 5, 9, 13]]
    result = rotate_90(matrix)
    assert result == expected

def test_rotate_180_correctness():
    """
    Test rotate_180 using the default matrix size (4x4) and verify against the known expected output from doctests.
    """
    # FIX: Explicitly test the main rotation function with the default matrix to ensure coverage on the main path.
    matrix = make_matrix()
    expected = [[16, 15, 14, 13], [12, 11, 10, 9], [8, 7, 6, 5], [4, 3, 2, 1]]
    result = rotate_180(matrix)
    assert result == expected

def test_rotate_270_correctness():
    """
    Test rotate_270 using the default matrix size (4x4) and verify against the known expected output from doctests.
    """
    # FIX: Explicitly test the main rotation function with the default matrix to ensure coverage on the main path.
    matrix = make_matrix()
    expected = [[13, 9, 5, 1], [14, 10, 6, 2], [15, 11, 7, 3], [16, 12, 8, 4]]
    result = rotate_270(matrix)
    assert result == expected

def test_make_matrix_equality_property():
    """
    Test the property that make_matrix(N) equals make_matrix(N+1) when N is positive, as per doctest.
    """
    # FIX: Ensure the equality check logic is tested explicitly.
    assert make_matrix() == make_matrix(4)

def test_transpose_square_matrix():
    """
    Test the transpose function on a standard 4x4 matrix to ensure correct transposition logic.
    """
    matrix = make_matrix()
    expected = [
        [1, 5, 9, 13],
        [2, 6, 10, 14],
        [3, 7, 11, 15],
        [4, 8, 12, 16]
    ]
    result = transpose(matrix)
    assert result == expected

def test_reverse_row_function():
    """
    Test reverse_row function to ensure it reverses the order of rows correctly.
    """
    matrix = [[1, 2], [3, 4], [5, 6]]
    expected = [[5, 6], [3, 4], [1, 2]]
    result = reverse_row(matrix)
    assert result == expected

def test_reverse_column_function():
    """
    Test reverse_column function to ensure it reverses the elements within each row (column reversal).
    """