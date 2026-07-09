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

def test_spiral_traversal_rectangular_matrix():
    """Test spiral traversal on a wider rectangular matrix (3x4)."""
    matrix = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12]
    ]
    # Expected: [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
    expected = [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
    assert spiral_traversal(matrix) == expected

def test_spiral_traversal_empty_matrix():
    """Test spiral traversal on an empty matrix."""
    matrix = []
    expected = []
    assert spiral_traversal(matrix) == expected

def test_spiral_traversal_matrix_with_empty_rows():
    """Test spiral traversal on a matrix containing empty rows (should handle gracefully if possible, though input structure implies rectangular)."""
    # Based on implementation, len(matrix[0]) will fail if matrix is [[]]
    # Assuming valid rectangular input where all rows have the same length, even if 0.
    matrix = [
        [],
        []
    ]
    expected = []
    assert spiral_traversal(matrix) == expected

def test_spiral_traversal_single_element_matrix():
    """Test spiral traversal on a matrix with a single element."""
    matrix = [[42]]
    expected = [42]
    assert spiral_traversal(matrix) == expected