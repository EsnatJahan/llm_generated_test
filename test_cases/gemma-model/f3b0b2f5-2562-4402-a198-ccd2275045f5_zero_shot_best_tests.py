from __future__ import annotations
import pytest
from source_module import minimum_cost_path

def test_minimum_cost_path_example_one():
    """
    Tests the minimum cost path for the first example provided in the docstring.
    Expected result is 6.
    """
    matrix = [[2, 1], [3, 1], [4, 2]]
    expected_output = 6
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_example_two():
    """
    Tests the minimum cost path for the second example provided in the docstring.
    Expected result is 7.
    """
    matrix = [[2, 1, 4], [2, 1, 3], [3, 2, 1]]
    expected_output = 7
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_simple_2x2():
    """
    Tests a simple 2x2 matrix case.
    Path options: (2 -> 1 -> 1) cost 4, or (2 -> 3 -> 1) cost 6. Min cost is 4.
    """
    matrix = [[2, 3], [4, 1]]
    # Preprocessing:
    # Row 0: [2, 2+1=3]
    # Col 0: [2, 2+4=6]
    # Update:
    # matrix[1][1] = 1 + min(matrix[0][1]=3, matrix[1][0]=6) = 1 + 3 = 4
    expected_output = 4
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_3x3_simple():
    """
    Tests a 3x3 matrix with simple values.
    Matrix: [[1, 2, 3], [4, 1, 2], [3, 1, 1]]
    """
    matrix = [
        [1, 2, 3],
        [4, 1, 2],
        [3, 1, 1]
    ]
    # Preprocessing:
    # Row 0: [1, 3, 6]
    # Col 0: [1, 5, 8]
    # Update:
    # matrix[1][1] = 1 + min(3, 5) = 4
    # matrix[1][2] = 2 + min(6, 4) = 6
    # matrix[2][1] = 1 + min(4, 8) = 5
    # matrix[2][2] = 1 + min(6, 5) = 6
    expected_output = 6
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_single_row():
    """
    Tests a 1xN matrix (edge case, though input constraints usually imply N>=1).
    If matrix is [[a, b, c]], preprocessing first row does nothing.
    Preprocessing first column does nothing.
    Update loop range(1, 1) is empty. Returns matrix[-1][-1] which is matrix[0][2].
    """
    matrix = [[10, 20, 30]]
    # Since the update loop (i from 1 to 0) is skipped, the result is the value at the bottom right, which is matrix[0][2] = 30.
    expected_output = 30
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_single_col():
    """
    Tests an Nx1 matrix (edge case).
    If matrix is [[10], [20], [30]]:
    Preprocessing first row does nothing.
    Preprocessing first column: [10, 30, 60]
    Update loop: i=1, j range(1, 1) is empty. i=2, j range(1, 1) is empty.
    Returns matrix[-1][-1] which is matrix[2][0] = 60.
    """
    matrix = [[10], [20], [30]]
    expected_output = 60
    assert minimum_cost_path(matrix) == expected_output

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import minimum_cost_path

def test_minimum_cost_path_doc_example_one():
    """
    Test case derived directly from the first doctest example.
    minimum_cost_path([[2, 1], [3, 1], [4, 2]]) should return 6.
    """
    matrix = [[2, 1], [3, 1], [4, 2]]
    expected_output = 6
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_doc_example_two():
    """
    Test case derived directly from the second doctest example.
    minimum_cost_path([[2, 1, 4], [2, 1, 3], [3, 2, 1]]) should return 7.
    """
    matrix = [[2, 1, 4], [2, 1, 3], [3, 2, 1]]
    expected_output = 7
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_2x2_simple():
    """
    FIX: This test failed previously. Testing a simple 2x2 matrix to ensure
    the core logic (preprocessing and dynamic programming) works correctly for small inputs.
    For [[a, b], [c, d]], the result should be a + b + min(c, a) + d or a + c + b + d etc.
    The logic should be:
    1. Row 0: [a, a+b]
    2. Col 0: [a, a+c]
    3. DP: matrix[1][1] = d + min(matrix[0][1], matrix[1][0])
    """
    matrix = [[1, 2], [3, 4]]
    # Preprocessing:
    # Row 0: [1, 1+2=3]
    # Col 0: [1, 1+3=4]
    # DP:
    # matrix[1][1] = 4 + min(matrix[0][1]=3, matrix[1][0]=4) = 4 + 3 = 7
    expected_output = 7
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_3x3_simple():
    """
    Test case for a standard 3x3 matrix to verify the DP transition logic across multiple steps.
    This ensures the core loop structure is correct beyond the 2x2 case.
    """
    matrix = [
        [1, 2, 3],
        [4, 1, 5],
        [6, 2, 1]
    ]
    # Preprocessing:
    # Row 0: [1, 3, 6]
    # Col 0: [1, 5, 11]
    # DP:
    # M[1][1] = 1 + min(M[0][1]=3, M[1][0]=5) = 1 + 3 = 4
    # M[1][2] = 5 + min(M[0][2]=6, M[1][1]=4) = 5 + 4 = 9
    # M[2][1] = 2 + min(M[1][1]=4, M[2][0]=11) = 2 + 4 = 6
    # M[2][2] = 1 + min(M[1][2]=9, M[2][1]=6) = 1 + 6 = 7
    expected_output = 7
    assert minimum_cost_path(matrix) == expected_output

def test_minimum_cost_path_single_row():
    """
    FIX: This test failed previously. Testing a single-row matrix (1xN) or a matrix
    where the DP only relies on the first row preprocessing.
    If matrix is 1xN, the preprocessing for the first column loop (range(1, len(matrix)))
    will not run, and the DP loop (range(1, len(matrix))) will not run if len(matrix) is 1.
    If len(matrix) > 1 and len(matrix[0]) > 1, it should work based on row preprocessing.
    """
    matrix