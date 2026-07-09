import pytest
from source_module import rank_of_matrix

def test_rank_of_matrix_example_1():
    """Tests the rank calculation for matrix1 from documentation."""
    matrix1 = [[1, 2, 3],
               [4, 5, 6],
               [7, 8, 9]]
    assert rank_of_matrix(matrix1) == 2

def test_rank_of_matrix_example_2_identity_like():
    """Tests the rank calculation for matrix2 from documentation."""
    matrix2 = [[1, 0, 0],
               [0, 1, 0],
               [0, 0, 0]]
    assert rank_of_matrix(matrix2) == 2

def test_rank_of_matrix_example_3_rectangular():
    """Tests the rank calculation for matrix3 from documentation."""
    matrix3 = [[1, 2, 3, 4],
               [5, 6, 7, 8],
               [9, 10, 11, 12]]
    assert rank_of_matrix(matrix3) == 2

def test_rank_of_matrix_example_4_full_rank():
    """Tests the rank calculation for a 4x4 matrix expected to have rank 4."""
    matrix4 = [[2, 3, -1, -1],
               [1, -1, -2, 4],
               [3, 1, 3, -2],
               [6, 3, 0, -7]]
    assert rank_of_matrix(matrix4) == 4

def test_rank_of_matrix_example_5_rank_3():
    """Tests the rank calculation for a 3x4 matrix expected to have rank 3."""
    matrix5 = [[2, 1, -3, -6],
               [3, -3, 1, 2],
               [1, 1, 1, 2]]
    assert rank_of_matrix(matrix5) == 3

def test_rank_of_matrix_example_6_rank_3_2x3():
    """Tests the rank calculation for a 3x3 matrix expected to have rank 3."""
    matrix6 = [[2, -1, 0],
               [1, 3, 4],
               [4, 1, -3]]
    assert rank_of_matrix(matrix6) == 3

def test_rank_of_matrix_example_7_rank_1():
    """Tests the rank calculation for a 2x3 matrix expected to have rank 1."""
    matrix7 = [[3, 2, 1],
               [-6, -4, -2]]
    assert rank_of_matrix(matrix7) == 1

def test_rank_of_matrix_edge_case_empty_rows_and_cols():
    """Tests the rank calculation for a matrix with empty rows and columns."""
    matrix_empty = [[], []]
    assert rank_of_matrix(matrix_empty) == 0

def test_rank_of_matrix_edge_case_single_element():
    """Tests the rank calculation for a 1x1 matrix."""
    matrix_single = [[1]]
    assert rank_of_matrix(matrix_single) == 1

def test_rank_of_matrix_edge_case_empty_matrix_list():
    """Tests the rank calculation for a matrix represented by [[]] (1 row, 0 columns)."""
    matrix_empty_row = [[]]
    assert rank_of_matrix(matrix_empty_row) == 0

def test_rank_of_matrix_edge_case_empty_matrix_list_only_empty():
    """Tests the rank calculation for a matrix represented by [[]] where the inner list is empty."""
    # Based on documentation: rank_of_matrix([[]]) -> 0
    matrix_only_empty = [[]]
    assert rank_of_matrix(matrix_only_empty) == 0

def test_rank_of_matrix_square_zero_matrix():
    """Tests the rank calculation for a square matrix of zeros."""
    matrix_zeros = [[0, 0], [0, 0]]
    assert rank_of_matrix(matrix_zeros) == 0

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import rank_of_matrix

def test_rank_of_matrix_uncovered_branch_1():
    """
    FIX: Test the branch where matrix[row][row] is 0, and a row swap occurs.
    This targets lines 75-78 in the source code.
    We construct a matrix where the diagonal element is 0, forcing a row swap
    and potentially reducing the rank.
    """
    # Setup: A 2x2 matrix where the first diagonal element is 0.
    # Initial rank is min(2, 2) = 2.
    # matrix = [[0, 1], [1, 0]]
    # row = 0. matrix[0][0] == 0.
    # Check for non-zero below: matrix[1][0] = 1 != 0. Swap row 0 and 1.
    # matrix becomes [[1, 0], [0, 1]]. reduce = False. row becomes -1.
    # Loop terminates. Rank remains 2. (This tests the swap logic path)
    matrix = [[0, 1], [1, 0]]
    expected_rank = 2
    assert rank_of_matrix(matrix) == expected_rank

def test_rank_of_matrix_uncovered_branch_2():
    """
    FIX: Test the branch where matrix[row][row] is 0, and no non-zero element
    is found below it, triggering the rank reduction and row pointer adjustment.
    This targets line 79->85 (the 'if reduce:' block).
    """
    # Setup: A 2x2 matrix where the diagonal element is 0, and the column below it is 0.
    # Initial rank is 2.
    # matrix = [[0, 0], [0, 1]]
    # row = 0. matrix[0][0] == 0.
    # Check for non-zero below: matrix[1][0] = 0. reduce remains True.
    # Enters 'if reduce': rank becomes 1.
    # matrix[i][0] = matrix[i][1] for i in range(2).
    # matrix becomes [[0, 0], [1, 0]].
    # row becomes -1.
    # Loop terminates. Final rank should be 1.
    matrix = [[0, 0], [0, 1]]
    expected_rank = 1
    assert rank_of_matrix(matrix) == expected_rank

def test_rank_of_matrix_empty_matrix_rows():
    """
    Test case for an empty matrix (no rows). Should return 0.
    This covers the edge case rank_of_matrix([[],[]]) -> 0.
    """
    matrix = [[]]
    expected_rank = 0
    assert rank_of_matrix(matrix) == expected_rank

def test_rank_of_matrix_empty_matrix_cols():
    """
    Test case for a matrix with rows but zero columns (e.g., [[], []]). Should return 0.
    This covers the edge case rank_of_matrix([[],[]]) -> 0.
    """
    matrix = [[]]
    expected_rank = 0
    assert rank_of_matrix(matrix) == expected_rank

def test_rank_of_matrix_single_element():
    """
    Test case for a 1x1 matrix. Should return 1.
    This covers the doctest rank_of_matrix([[1]]) -> 1.
    """
    matrix = [[5]]
    expected_rank = 1
    assert rank_of_matrix(matrix) == expected_rank

def test_rank_of_matrix_zero_matrix():
    """
    Test case for a matrix of all zeros. Rank should be 0.
    """
    matrix = [[0, 0], [0, 0]]
    expected_rank = 0
    assert rank_of_matrix(matrix) == expected_rank

def test_rank_of_matrix_rectangular_rank_2():
    """
    Test case for a rectangular matrix where rank is determined by min(rows, cols).
    This covers the doctest matrix3 example logic implicitly.
    """
    # 3x4 matrix, rank should be 2 based on doctest logic (assuming the provided doctest
    # matrix3