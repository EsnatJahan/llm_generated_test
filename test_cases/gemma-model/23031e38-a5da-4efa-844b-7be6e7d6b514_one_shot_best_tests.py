import pytest
from source_module import rotate_clockwise, rotate_counterclockwise, top_left_invert, bottom_left_invert

def test_rotate_clockwise_square_matrix():
    """Test rotating a standard 3x3 matrix clockwise."""
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    expected = [
        [7, 4, 1],
        [8, 5, 2],
        [9, 6, 3]
    ]
    assert rotate_clockwise(matrix) == expected

def test_rotate_clockwise_rectangular_matrix():
    """Test rotating a rectangular matrix (2x3) clockwise."""
    matrix = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    expected = [
        [4, 1],
        [5, 2],
        [6, 3]
    ]
    assert rotate_clockwise(matrix) == expected

def test_rotate_clockwise_single_row():
    """Test rotating a single-row matrix clockwise."""
    matrix = [[1, 2, 3, 4]]
    expected = [[4, 1, 2, 3]]
    assert rotate_clockwise(matrix) == expected

def test_rotate_clockwise_single_column():
    """Test rotating a single-column matrix clockwise."""
    matrix = [[1], [2], [3]]
    expected = [[3], [2], [1]]
    assert rotate_clockwise(matrix) == expected

def test_rotate_clockwise_empty_matrix():
    """Test rotating an empty matrix."""
    matrix = []
    expected = []
    assert rotate_clockwise(matrix) == expected

def test_rotate_clockwise_single_element():
    """Test rotating a matrix with a single element."""
    matrix = [[5]]
    expected = [[5]]
    assert rotate_clockwise(matrix) == expected

def test_rotate_counterclockwise_square_matrix():
    """Test rotating a standard 3x3 matrix counter-clockwise."""
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    expected = [
        [3, 6, 9],
        [2, 5, 8],
        [1, 4, 7]
    ]
    assert rotate_counterclockwise(matrix) == expected

def test_rotate_counterclockwise_rectangular_matrix():
    """Test rotating a rectangular matrix (2x3) counter-clockwise."""
    matrix = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    expected = [
        [3, 6],
        [2, 5],
        [1, 4]
    ]
    assert rotate_counterclockwise(matrix) == expected

def test_rotate_counterclockwise_single_row():
    """Test rotating a single-row matrix counter-clockwise."""
    matrix = [[1, 2, 3, 4]]
    expected = [[2, 3, 4, 1]]
    assert rotate_counterclockwise(matrix) == expected

def test_rotate_counterclockwise_single_column():
    """Test rotating a single-column matrix counter-clockwise."""
    matrix = [[1], [2], [3]]
    expected = [[1], [2], [3]]
    assert rotate_counterclockwise(matrix) == expected

def test_rotate_counterclockwise_empty_matrix():
    """Test rotating an empty matrix."""
    matrix = []
    expected = []
    assert rotate_counterclockwise(matrix) == expected

def test_top_left_invert_square_matrix():
    """Test inverting the top-left corner (which seems to be a copy operation based on logic)."""
    matrix = [
        [1, 2],
        [3, 4]
    ]
    # Based on the implementation, top_left_invert seems to just copy the matrix.
    expected = [
        [1, 2],
        [3, 4]
    ]
    assert top_left_invert(matrix) == expected