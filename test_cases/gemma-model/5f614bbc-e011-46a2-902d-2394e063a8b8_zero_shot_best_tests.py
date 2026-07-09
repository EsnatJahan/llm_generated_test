import pytest
from source_module import spiral_traversal

def test_spiral_traversal_3x3_matrix():
    """Test spiral traversal on a standard 3x3 matrix."""
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    expected = [1, 2, 3, 6, 9, 8, 7, 4, 5]
    assert spiral_traversal(matrix) == expected

def test_spiral_traversal_1x1_matrix():
    """Test spiral traversal on a 1x1 matrix."""
    matrix = [[5]]
    expected = [5]
    assert spiral_traversal(matrix) == expected

def test_spiral_traversal_1xN_matrix():
    """Test spiral traversal on a 1xN matrix (single row)."""
    matrix = [[1, 2, 3, 4]]
    expected = [1, 2, 3, 4]
    assert spiral_traversal(matrix) == expected

def test_spiral_traversal_Mx1_matrix():
    """Test spiral traversal on an Mx1 matrix (single column)."""
    matrix = [
        [1],
        [2],
        [3]
    ]
    expected = [1, 2, 3]
    assert spiral_traversal(matrix) == expected

def test_spiral_traversal_2x2_matrix():
    """Test spiral traversal on a 2x2 matrix."""
    matrix = [
        [1, 2],
        [3, 4]
    ]
    expected = [1, 2, 4, 3]
    assert spiral_traversal(matrix) == expected

def test_spiral_traversal_2x3_matrix():
    """Test spiral traversal on a 2x3 matrix."""
    matrix = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    # Expected: [1, 2, 3, 6, 5, 4]
    expected = [1, 2, 3, 6, 5, 4]
    assert spiral_traversal(matrix) == expected

def test_spiral_traversal_3x2_matrix():
    """Test spiral traversal on a 3x2 matrix."""
    matrix = [
        [1, 2],
        [3, 4],
        [5, 6]
    ]
    # Expected: [1, 2, 4, 6, 5, 3]
    expected = [1, 2, 4, 6, 5, 3]
    assert spiral_traversal(matrix) == expected

def test_spiral_traversal_empty_matrix():
    """Test spiral traversal on an empty matrix."""
    matrix = []
    expected = []
    assert spiral_traversal(matrix) == expected

def test_spiral_traversal_matrix_with_empty_rows():
    """Test spiral traversal on a matrix containing empty rows (should handle gracefully if matrix[0] exists)."""
    # Based on the code, if matrix is [[], []], len(matrix[0]) will raise IndexError if matrix is not empty.
    # Assuming valid input where if matrix is not empty, rows have consistent length based on standard matrix definition.
    # Testing a matrix where the first row is empty (if allowed by input constraints, though usually matrices are rectangular).
    # If matrix = [[]], len(matrix) = 1, len(matrix[0]) = 0. col_end = -1. Loop condition fails immediately.
    matrix = [[]]
    expected = []
    assert spiral_traversal(matrix) == expected

def test_spiral_traversal_matrix_with_zero_columns():
    """Test spiral traversal on a matrix with zero columns (e.g., [[], []])."""
    matrix = [
        [],
        []
    ]
    expected = []
    assert spiral_traversal(matrix) == expected