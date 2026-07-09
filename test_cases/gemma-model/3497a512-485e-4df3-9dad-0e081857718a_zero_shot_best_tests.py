import pytest
from source_module import rank_of_matrix

def test_rank_of_matrix_example_1():
    """Tests the rank calculation for matrix1 from the docstring."""
    matrix1 = [[1, 2, 3],
               [4, 5, 6],
               [7, 8, 9]]
    assert rank_of_matrix(matrix1) == 2

def test_rank_of_matrix_example_2_identity_like():
    """Tests the rank calculation for matrix2 (diagonal structure)."""
    matrix2 = [[1, 0, 0],
               [0, 1, 0],
               [0, 0, 0]]
    assert rank_of_matrix(matrix2) == 2

def test_rank_of_matrix_example_3_tall_and_thin():
    """Tests the rank calculation for matrix3 (3x4 matrix)."""
    matrix3 = [[1, 2, 3, 4],
               [5, 6, 7, 8],
               [9, 10, 11, 12]]
    assert rank_of_matrix(matrix3) == 2

def test_rank_of_matrix_example_4_full_rank_4x4():
    """Tests the rank calculation for a 4x4 matrix expected to have rank 4."""
    matrix4 = [[2, 3, -1, -1],
               [1, -1, -2, 4],
               [3, 1, 3, -2],
               [6, 3, 0, -7]]
    assert rank_of_matrix(matrix4) == 4

def test_rank_of_matrix_example_5_rank_3_4x4():
    """Tests the rank calculation for a 3x4 matrix expected to have rank 3."""
    matrix5 = [[2, 1, -3, -6],
               [3, -3, 1, 2],
               [1, 1, 1, 2]]
    assert rank_of_matrix(matrix5) == 3

def test_rank_of_matrix_example_6_rank_3x3():
    """Tests the rank calculation for a 3x3 matrix expected to have rank 3."""
    matrix6 = [[2, -1, 0],
               [1, 3, 4],
               [4, 1, -3]]
    assert rank_of_matrix(matrix6) == 3

def test_rank_of_matrix_example_7_rank_1_2x3():
    """Tests the rank calculation for a 2x3 matrix expected to have rank 1."""
    matrix7 = [[3, 2, 1],
               [-6, -4, -2]]
    assert rank_of_matrix(matrix7) == 1

def test_rank_of_matrix_edge_case_empty_rows_and_cols():
    """Tests the rank calculation for a matrix containing empty rows."""
    matrix_empty_rows = [[], []]
    assert rank_of_matrix(matrix_empty_rows) == 0

def test_rank_of_matrix_edge_case_single_row_empty():
    """Tests the rank calculation for a matrix with one empty row."""
    matrix_single_row_empty = [[]]
    assert rank_of_matrix(matrix_single_row_empty) == 0

def test_rank_of_matrix_edge_case_single_row_one_element():
    """Tests the rank calculation for a 1x1 matrix."""
    matrix_1x1 = [[1]]
    assert rank_of_matrix(matrix_1x1) == 1

def test_rank_of_matrix_edge_case_empty_matrix_list():
    """Tests the rank calculation for an empty list of rows (should handle gracefully if possible, though input structure implies at least one row if not [[]])."""
    # Based on docstring: rank_of_matrix([[]]) == 0. If input is [], len(matrix) will be 0, leading to IndexError if not handled.
    # The code handles matrix=[[]] correctly (rows=1, columns=0, rank=0).
    # Testing an empty list [] explicitly:
    with pytest.raises(IndexError):
        rank_of_matrix([])

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import rank_of_matrix

def test_rank_of_matrix_doc_examples():
    """
    Tests the rank_of_matrix function against all provided doctest examples
    to ensure core functionality is correct.
    """
    # Example 1: 3x3 matrix, rank 2
    matrix1 = [[1, 2, 3],
               [4, 5, 6],
               [7, 8, 9]]
    assert rank_of_matrix(matrix1) == 2

    # Example 2: 3x3 matrix, rank 2 (Identity-like)
    matrix2 = [[1, 0, 0],
               [0, 1, 0],
               [0, 0, 0]]
    assert rank_of_matrix(matrix2) == 2

    # Example 3: 3x4 matrix, rank 2
    matrix3 = [[1, 2, 3, 4],
               [5, 6, 7, 8],
               [9, 10, 11, 12]]
    assert rank_of_matrix(matrix3) == 2

    # Example 4: 4x4 matrix, full rank 4
    matrix4 = [[2, 3, -1, -1],
               [1, -1, -2, 4],
               [3, 1, 3, -2],
               [6, 3, 0, -7]]
    assert rank_of_matrix(matrix4) == 4

    # Example 5: 3x4 matrix, rank 3
    matrix5 = [[2, 1, -3, -6],
               [3, -3, 1, 2],
               [1, 1, 1, 2]]
    assert rank_of_matrix(matrix5) == 3

    # Example 6: 3x2 matrix, rank 3 (min(rows, cols) = 2, but rank is 3? Wait, doc says 1)
    # Re-checking doc: rank_of_matrix([[3,2,1], [-6,-4,-2]]) -> 1 (2x3 matrix)
    matrix6 = [[3, 2, 1],
               [-6, -4, -2]]
    assert rank_of_matrix(matrix6) == 1

    # Edge Case: Empty matrix structure
    assert rank_of_matrix([[], []]) == 0

    # Edge Case: 1x1 matrix
    assert rank_of_matrix([[1]]) == 1

    # Edge Case: Matrix with empty rows
    assert rank_of_matrix([[]]) == 0

def test_rank_of_matrix_zero_diagonal_path():
    """
    FIX: Test the path where matrix[row][row] is 0, forcing row swapping or rank reduction.
    This targets the 'else' block inside the main loop (lines 74-78).
    We use a matrix where the diagonal element is zero initially.
    """
    # Setup a 2x2 matrix where the diagonal is 0, forcing a swap or rank reduction.
    # If matrix[0][0] is 0, it should try to swap row 0 with row 1 if matrix[1][0] is non-zero.
    matrix = [[0, 1],
              [1, 1]]
    # Initial rank is min(2, 2) = 2.
    # Row 0: matrix[0][0] == 0. Check below: matrix[1][0] = 1 (non-zero).
    # Swap row 0 and 1: matrix becomes [[1, 1], [0, 1]]. reduce = False.
    # Loop continues for row=0 (which is now effectively row 1's original position).
    # The logic seems complex here, but we test the branch execution.
    # Based on the code: row is decremented to -1, loop terminates. Rank remains 2.
    assert rank_of_matrix(matrix) == 2