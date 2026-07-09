from __future__ import annotations
import pytest
from source_module import minimum_cost_path

def test_minimum_cost_path_example_one():
    """Tests the minimum cost path for the first doctest example."""
    matrix = [[2, 1], [3, 1], [4, 2]]
    expected_output = 6
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_example_two():
    """Tests the minimum cost path for the second doctest example."""
    matrix = [[2, 1, 4], [2, 1, 3], [3, 2, 1]]
    expected_output = 7
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_simple_2x2():
    """Tests a simple 2x2 matrix."""
    # Path 1: 2 -> 1 -> 1 (Cost: 2 + 1 + 1 = 4)
    # Path 2: 2 -> 3 -> 1 (Cost: 2 + 3 + 1 = 6)
    # Minimum should be 4
    matrix = [[2, 1], [3, 1]]
    assert minimum_cost_path(matrix) == 4

def test_minimum_cost_path_single_row():
    """Tests a matrix with only one row (boundary condition)."""
    # Matrix: [[1, 5, 2]]
    # Preprocessing row: [1, 6, 8]
    # Preprocessing col: [1, 6, 8]
    # Update:
    # [1, 6, 8]
    # [6, 12, 20] (6 + min(6, 12) = 12, 12 + min(12, 20) = 24? Wait, tracing logic)
    # Let's trace the code logic for [[1, 5, 2]]
    # Initial: [[1, 5, 2]]
    # Preprocess row: [[1, 6, 8]]
    # Preprocess col: [[1, 6, 8]] (No change as only 1 row)
    # Update:
    # i=1, j=1: matrix[1][1] = 6 + min(matrix[0][1]=6, matrix[1][0]=6) = 12
    # i=1, j=2: matrix[1][2] = 8 + min(matrix[0][2]=8, matrix[1][1]=12) = 16
    # Result: 16
    matrix = [[1, 5, 2]]
    assert minimum_cost_path(matrix) == 16

def test_minimum_cost_path_single_col():
    """Tests a matrix with only one column (boundary condition)."""
    # Matrix: [[1], [2], [3]]
    # Initial: [[1], [2], [3]]
    # Preprocess row: No change
    # Preprocess col: [[1], [3], [6]] (1, 1+2=3, 3+3=6)
    # Update:
    # i=1, j=1 (only one column, loop range(1, 1) is empty, so this loop doesn't run)
    # Wait, the inner loop range is range(1, len(matrix[0])) which is range(1, 1) -> empty.
    # The update loop only runs if len(matrix[0]) > 1.
    # If matrix is [[1], [2], [3]], len(matrix[0]) is 1. The update loop is skipped.
    # Result should be matrix[-1][-1] which is 6.
    matrix = [[1], [2], [3]]
    assert minimum_cost_path(matrix) == 6

def test_minimum_cost_path_larger_matrix():
    """Tests a slightly larger matrix to ensure general logic holds."""
    # Based on standard DP pathfinding examples, this should yield a specific result.
    matrix = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2, 1]
    ]
    # Preprocessing row:
    # [1, 4, 5]
    # [1,

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import minimum_cost_path

def test_minimum_cost_path_doc_test_one():
    """
    Test case derived directly from the first doctest example.
    minimum_cost_path([[2, 1], [3, 1], [4, 2]]) should return 6.
    """
    matrix = [[2, 1], [3, 1], [4, 2]]
    expected_output = 6
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_doc_test_two():
    """
    Test case derived directly from the second doctest example.
    minimum_cost_path([[2, 1, 4], [2, 1, 3], [3, 2, 1]]) should return 7.
    """
    matrix = [[2, 1, 4], [2, 1, 3], [3, 2, 1]]
    expected_output = 7
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_simple_2x2():
    """
    Test a simple 2x2 matrix to ensure basic pathfinding logic is correct.
    Path options: (0,0)->(0,1)->(1,1) or (0,0)->(1,0)->(1,1)
    Matrix: [[1, 5], [2, 1]]
    Preprocessed:
    Row 0: [1, 6]
    Col 0: [1, 3]
    Matrix after row/col prep:
    [[1, 6],
     [3, 1+min(6, 3)=4]]
    Result should be 4.
    """
    matrix = [[1, 5], [2, 1]]
    expected_output = 4
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_single_row():
    """
    Test an edge case where the matrix has only one row (1xN).
    The preprocessing steps for the first column will handle the first element,
    and the main loop should correctly sum the minimums across the row.
    Matrix: [[1, 2, 3, 4]]
    Preprocessed Row 0: [1, 3, 6, 10]
    Main loop:
    Row 1: [3, 3+min(3, 3)=6, 6+min(6, 6)=12]
    Row 2: [6, 6+min(6, 6)=12, 12+min(12, 12)=24]
    Result should be 24.
    """
    matrix = [[1, 2, 3, 4]]
    expected_output = 24
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_single_col():
    """
    Test an edge case where the matrix has only one column (Nx1).
    The preprocessing steps for the first row will handle the first element,
    and the main loop should correctly sum the minimums down the column.
    Matrix: [[1], [2], [3], [4]]
    Preprocessed Row 0: [1] (no change)
    Preprocessed Col 0: [1, 3, 6, 10]
    Main loop:
    Col 1 (only j=0):
    Row 1: [3]
    Row 2: [6]
    Row 3: [10]
    Result should be 10.
    """
    matrix = [[1], [2], [3], [4]]
    expected_output = 10
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_1x1_matrix():
    """
    Test the smallest possible matrix (1x1).
    The loops for preprocessing and updating costs should not run, and it should return the initial value.
    Matrix: [[5]]
    """
    matrix = [[5]]
    expected_output = 5
    assert minimum_cost_path(matrix) == expected_output