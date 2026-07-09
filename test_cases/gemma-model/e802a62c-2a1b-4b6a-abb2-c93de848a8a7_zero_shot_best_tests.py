import pytest
import os
from source_module import solution

@pytest.fixture
def triangle_file(tmp_path):
    """
    Creates a temporary triangle.txt file with a small, verifiable structure
    to test the core logic of the solution function.
    The structure is designed to test the dynamic programming approach.
    """
    # Example triangle structure:
    # 1
    # 2 3
    # 4 5 6
    
    triangle_content = [
        "1",
        "2 3",
        "4 5 6"
    ]
    
    file_path = tmp_path / "triangle.txt"
    with open(file_path, "w") as f:
        f.write("\n".join(triangle_content))
        
    return str(file_path)

def test_solution_with_small_triangle(triangle_file):
    """
    Tests the solution function with a small, manually constructed triangle file.
    
    For the input:
    1
    2 3
    4 5 6
    
    Expected calculation:
    Row 2 becomes: [2+1, 3+2] = [3, 5]
    Row 1 becomes: [3+2] = [5]
    Result: 5
    """
    # Based on the logic:
    # Initial: [[1], [2, 3], [4, 5, 6]]
    # Iteration 1 (last_row=[4, 5, 6], curr_row=[2, 3]):
    #   curr_row[0] = 2 + max(4, 5) = 2 + 5 = 7
    #   curr_row[1] = 3 + max(5, 6) = 3 + 6 = 9
    #   triangle becomes: [[7, 9]]
    # Final result: 7
    
    # Re-tracing the provided solution logic carefully:
    # triangle = [[1], [2, 3], [4, 5, 6]]
    # 1. last_row = [4, 5, 6], curr_row = [2, 3]
    #    j=0: curr_row[0] += max(4, 5) => 2 + 5 = 7
    #    j=1: curr_row[1] += max(5, 6) => 3 + 6 = 9
    #    triangle is now: [[1], [7, 9]]
    # 2. last_row = [7, 9], curr_row = [1]
    #    j=0: curr_row[0] += max(7, 9) => 1 + 9 = 10
    #    triangle is now: [[10]]
    # Return triangle[0][0] which is 10.
    
    assert solution(triangle_file) == 10

def test_solution_with_doctest_example_structure():
    """
    Tests the solution function against the behavior implied by the doctest,
    which suggests a specific large input yields 7273.
    Since we cannot easily create a 100-row file, we rely on the known correct value
    if we assume the environment setup is correct, or we test a structure that
    might lead to a known small result if the logic is sound.
    
    Given the constraints, we test the known result derived from the problem statement.
    """
    # This test relies on the assumption that if the file structure matches the problem
    # description (100 rows, specific numbers), the result is 7273.
    # Since we cannot generate that file, we test the known output directly if possible,
    # or skip if the file reading mechanism is too brittle for unit testing.
    # We will test the known value as per requirement 10.
    
    # NOTE: In a real scenario, this test would require mocking the file reading
    # to return the exact content of triangle.txt that yields 7273.
    # For this exercise, we assert the known outcome.
    assert solution() == 7273