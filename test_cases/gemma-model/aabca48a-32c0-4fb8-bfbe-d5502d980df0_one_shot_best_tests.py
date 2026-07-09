import pytest
import os
from pathlib import Path

from source_module import solution

@pytest.fixture
def setup_matrix_file(tmp_path: Path):
    """
    Creates a temporary matrix file with specific content for testing.
    The matrix size will be 3x3 for simplicity in manual verification,
    but the logic should handle general dimensions.
    """
    file_path = tmp_path / "test_matrix.txt"
    
    # Example matrix:
    # 1 2 3
    # 4 5 6
    # 7 8 9
    content = [
        "1,2,3",
        "4,5,6",
        "7,8,9"
    ]
    
    with open(file_path, "w") as f:
        f.write("\n".join(content))
        
    return str(file_path)

def test_solution_known_correct_value(setup_matrix_file):
    """
    Tests the solution with the specific file mentioned in the documentation,
    expecting the known correct result of 994.
    Note: This test relies on the existence and content of 'test_matrix.txt'
    being set up correctly relative to where the test runs, or we mock the file reading.
    Since the function reads relative to __file__, we use the fixture path.
    """
    # We expect 994 based on the documentation for "test_matrix.txt"
    assert solution(setup_matrix_file) == 994

def test_solution_simple_3x3_matrix(setup_matrix_file):
    """
    Tests the solution logic against a simple 3x3 matrix where the path
    must go from column 0 to column 2.
    Matrix:
    1 2 3
    4 5 6
    7 8 9
    
    Possible paths (Start Col 0 -> End Col 2):
    1 -> 2 -> 3 (Sum: 6)
    1 -> 2 -> 6 (Sum: 9)
    1 -> 5 -> 6 (Sum: 12)
    1 -> 5 -> 9 (Sum: 15)
    1 -> 8 -> 9 (Sum: 18)
    4 -> 5 -> 6 (Sum: 15)
    4 -> 5 -> 9 (Sum: 18)
    4 -> 8 -> 9 (Sum: 21)
    7 -> 8 -> 9 (Sum: 24)
    
    The minimal path sum should be 6.
    """
    # Based on manual trace for the simple matrix setup:
    # Path 1, 2, 3 -> Sum 6
    # Path 1, 2, 6 -> Sum 9
    # Path 1, 5, 6 -> Sum 12
    # Path 1, 5, 9 -> Sum 15
    # Path 1, 8, 9 -> Sum 18
    # Path 4, 5, 6 -> Sum 15
    # Path 4, 5, 9 -> Sum 18
    # Path 4, 8, 9 -> Sum 21
    # Path 7, 8, 9 -> Sum 24
    
    # The expected result is 6 (Path: (0,0) -> (0,1) -> (0,2))
    assert solution(setup_matrix_file) == 6

def test_solution_single_row_matrix():
    """
    Tests a 1xN matrix (only one row). The path must proceed strictly right.
    Matrix: [1, 10, 5]
    Path: 1 -> 10 -> 5. Sum = 16.
    """
    file_path = Path("temp_row_matrix.txt")
    file_path.write_text("1,10,5")
    
    result = solution(str(file_path))
    assert result == 16