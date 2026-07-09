import pytest
import os
from pathlib import Path

from source_module import solution

@pytest.fixture
def create_test_matrix(tmp_path: Path):
    """
    Fixture to create a temporary matrix file for testing the solution function.
    """
    # Define a simple 3x3 matrix for predictable testing
    matrix_content = [
        "1,2,3",
        "4,5,6",
        "7,8,9"
    ]
    test_filename = tmp_path / "test_matrix.txt"
    test_filename.write_text("\n".join(matrix_content))
    return str(test_filename)

# --- New tests from Iteration 2 ---
from unittest.mock import mock_open
import os
import pytest
from unittest.mock import patch
from source_module import solution

# FIX: Test the function with a minimal, known matrix structure to verify the DP logic,
# focusing on the initialization and the first column calculation.
def test_solution_minimal_case():
    """Tests the solution with a very small, manually constructed matrix to verify DP logic."""
    # Setup a 3x3 matrix where the path is clearly defined.
    # Left column: [1, 10, 100]
    # Right column: [1, 1, 1]
    # Expected path: Start at (0,0)=1. Move to (0,1)=10. Move to (0,2)=1. Sum = 12.
    # Or Start at (1,0)=10. Move to (1,1)=1. Move to (1,2)=1. Sum = 12.
    # Or Start at (2,0)=100. Move to (2,1)=1. Move to (2,2)=1. Sum = 102.
    # Minimal path sum should be 12.
    matrix = [
        [1, 10, 1],
        [10, 1, 1],
        [100, 1, 1]
    ]
    
    # We need to mock the file reading to inject this matrix.
    mock_file_content = "\n1,10,1\n10,1,1\n100,1,1"
    
    with patch('builtins.open', unittest.mock.mock_open(read_data=mock_file_content)):
        result = solution("mock_matrix.txt")
    
    assert result == 12

# FIX: Test the final return statement logic. The return statement is:
# return min(minimal_path_sums_row[-1] for minimal_path_sums_row in minimal_path_sums)
# This checks the minimum value in the last column of the DP table.
def test_solution_final_result_selection():
    """Tests that the function correctly selects the minimum value from the last column of the DP table."""
    # Setup a 2x3 matrix
    # Left: [10, 100]
    # Middle: [1, 1]
    # Right: [5, 10]
    matrix = [
        [10, 1, 5],
        [100, 1, 10]
    ]
    
    # Expected DP calculation:
    # j=0: minimal_path_sums = [[10, -1, -1], [100, -1, -1]]
    # j=1:
    #   i=0: minimal_path_sums[0][1] = min(10 + 1, -1 + 1) = 2 (Wait, initialization is based on left column only)
    #   The code initializes minimal_path_sums[i][0] = matrix[i][0]
    #   j=1, i=0:
    #     1. minimal_path_sums[0][1] = minimal_path_sums[0][0] + matrix[0][1] = 10 + 1 = 11
    #     2. minimal_path_sums[0][1] = min(11, minimal_path_sums[-1][1] + matrix[0][1]) -> This branch is skipped as i starts at 1.
    #     3. minimal_path_sums[0][1] = min(11, minimal_path_sums[1][1] + matrix[0][1]) -> minimal_path_sums[1][1] is -1 initially.
    #     Let's trace the actual code logic for j=1:
    #     1. minimal_path_sums[i][1] = minimal_path_sums[i][0] + matrix[i][1]
    #        [0][1] = 10 + 1 = 11
    #        [1][1] = 100 + 1 = 101
    #     2. minimal_path_sums[i][1] = min(minimal_path_sums[i][1], minimal_path_sums[i - 1][1] + matrix[i][1]) (i=1)
    #        [1][1]