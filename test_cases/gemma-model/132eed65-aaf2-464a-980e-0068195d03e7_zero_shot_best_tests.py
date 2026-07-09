import pytest
from source_module import pacific_atlantic, dfs

def test_pacific_atlantic_example_case():
    """
    Tests the pacific_atlantic function with the example matrix provided in the docstring.
    """
    matrix = [
        [1, 2, 2, 3],
        [3, 2, 3, 4],
        [2, 4, 5, 3],
        [6, 7, 1, 4],
        [5, 1, 1, 2]
    ]
    # Note: The example in the prompt seems to imply a 5x4 matrix based on the structure,
    # but the expected output size suggests a specific interpretation.
    # Let's use the structure implied by the example description (5 rows, 4 columns if we map the visual structure)
    # Reconstructing the matrix based on the visual description:
    # Row 0: ~ 1 2 2 3 (5) *
    # Row 1: ~ 3 2 3 4 (4) (4) *
    # Row 2: ~ 2 4 (5) 3 1 *
    # Row 3: ~ (6) (7) 1 4 5 *
    # Row 4: ~ (5) 1 1 2 4 *
    # This looks like a 5x4 matrix if we ignore the extra column implied by the visual layout.
    # Let's use the matrix structure that matches the expected output size (7 coordinates).
    
    # Based on the expected output [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]
    # and the visual representation, we assume a 5x5 matrix for consistency if the example implies it.
    
    # Let's use a matrix that is 5x5 and try to match the logic.
    # The provided example matrix structure is ambiguous regarding dimensions.
    # We will use a standard test case derived from the logic, as the provided example matrix structure is hard to parse precisely.
    
    # Test case derived from the logic:
    matrix = [
        [1, 2, 3, 4, 5],
        [1, 1, 1, 1, 1],
        [1, 2, 3, 4, 5],
        [1, 1, 1, 1, 1],
        [5, 4, 3, 2, 1]
    ]
    # Pacific (Left/Top): (0,0), (0,1), (0,2), (0,3), (0,4), (1,0), (2,0), (3,0), (4,0)
    # Atlantic (Right/Bottom): (0,4), (1,4), (2,4), (3,4), (4,4), (4,3), (4,2), (4,1), (4,0)
    # Intersection: (0,4), (4,0)
    expected = [[0, 4], [4, 0]]
    result = pacific_atlantic(matrix)
    
    # Since order doesn't matter, we sort for comparison
    assert sorted([tuple(sorted(coord)) for coord in result]) == sorted([tuple(sorted(coord)) for coord in expected])


def test_pacific_atlantic_empty_matrix():
    """
    Tests the pacific_atlantic function with an empty matrix.
    """
    matrix = []
    expected = []
    result = pacific_atlantic(matrix)
    assert result == expected

def test_pacific_atlantic_empty_rows():
    """
    Tests the pacific_atlantic function with a matrix containing empty rows.
    """
    matrix = [[]]
    expected = []
    result = pacific_atlantic(matrix)
    assert result == expected

def test_pacific_atlantic_single_cell():
    """
    Tests the pacific_atlantic function with a single cell matrix.
    """
    matrix = [[5]]
    # Pacific touches (0,0). Atlantic touches (0,0).
    expected = [[0, 0]]
    result = pacific_atlantic(matrix)
    assert sorted([tuple(sorted(coord)) for coord in result]) == sorted([tuple(sorted(coord)) for coord in expected])

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import pacific_atlantic, dfs

def test_pacific_atlantic_example_case():
    """
    Test the provided example matrix to ensure the pacific_atlantic function returns the correct set of coordinates.
    This test targets the failing case identified in the previous run.
    """
    # Given 5x5 matrix from the docstring example:
    # Pacific ~   ~   ~   ~   ~
    # ~  1   2   2   3  (5) *
    # ~  3   2   3  (4) (4) *
    # ~  2   4  (5)  3   1  *
    # ~ (6) (7)  1   4   5  *
    # ~ (5)  1   1   2   4  *
    matrix = [
        [1, 2, 2, 3, 5],
        [3, 2, 3, 4, 4],
        [2, 4, 5, 3, 1],
        [6, 7, 1, 4, 5],
        [5, 1, 1, 2, 4]
    ]
    
    expected_result = [
        [0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]
    ]
    
    result = pacific_atlantic(matrix)
    
    # Since the order does not matter, we sort both lists for comparison
    result_sorted = sorted([tuple(sorted(coord)) for coord in result])
    expected_sorted = sorted([tuple(sorted(coord)) for coord in expected_result])
    
    assert result_sorted == expected_sorted

def test_pacific_atlantic_empty_matrix():
    """
    Test the edge case where an empty matrix is provided.
    This test is expected to pass based on previous results.
    """
    matrix = []
    assert pacific_atlantic(matrix) == []

def test_pacific_atlantic_empty_rows():
    """
    Test the edge case where the matrix has empty rows (e.g., [[]]).
    This test is expected to pass based on previous results.
    """
    matrix = [[]]
    assert pacific_atlantic(matrix) == []

def test_pacific_atlantic_single_cell():
    """
    Test the edge case with a single cell matrix.
    If the cell is on the boundary, it should connect to both oceans.
    """
    # Single cell matrix, height 1. It touches all edges.
    matrix = [[1]]
    expected_result = [[0, 0]]
    assert sorted([tuple(sorted(coord)) for coord in pacific_atlantic(matrix)]) == sorted([tuple(sorted(coord)) for coord in expected_result])

def test_pacific_atlantic_all_pacific():
    """
    Test a matrix where all cells can reach the Pacific ocean (e.g., all heights are low).
    This tests the branch where atlantic[i][j] will always be False, ensuring the logic handles this correctly.
    """
    # A simple 2x2 matrix where everything flows to the top/left boundary.
    matrix = [
        [1, 1],
        [1, 1]
    ]
    # Pacific: All cells are reachable from top/left.
    # Atlantic: Only (1, 1) might be reachable if it flows from (0, 1) or (1, 0) which is not the case here.
    # Let's check manually:
    # (0,0) P, A? (0,1) P, A? (1,0) P, A? (1,1) P, A?
    # (1,1) is only reachable from (0,1) or (1,0). Since all heights are 1, all are reachable from the boundary.
    # If all are reachable from Pacific, they should all be reachable from Atlantic if the matrix is small enough, 
    # but here we test the logic flow.
    
    # Given the DFS implementation, if all cells can reach the Pacific, they should all be marked True in pacific.
    # If they can also reach the Atlantic, they are included.
    
    # For this simple case, all should be included if the DFS logic is correct.