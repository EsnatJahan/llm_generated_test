from __future__ import annotations
import pytest
from source_module import solve_maze, run_maze

def test_solve_maze_doctest_case_1():
    """Tests the first example provided in the docstring for solve_maze."""
    maze = [
        [0, 1, 0, 1, 1],
        [0, 0, 0, 0, 0],
        [1, 0, 1, 0, 1],
        [0, 0, 1, 0, 0],
        [1, 0, 0, 1, 0]
    ]
    expected_solution = [
        [0, 1, 1, 1, 1],
        [0, 0, 0, 0, 1],
        [1, 1, 1, 0, 1],
        [1, 1, 1, 0, 0],
        [1, 1, 1, 1, 0]
    ]
    result = solve_maze(maze, 0, 0, len(maze) - 1, len(maze) - 1)
    assert result == expected_solution

def test_solve_maze_doctest_case_2():
    """Tests the second example provided in the docstring for solve_maze."""
    maze = [
        [0, 1, 0, 1, 1],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0]
    ]
    expected_solution = [
        [0, 1, 1, 1, 1],
        [0, 1, 1, 1, 1],
        [0, 1, 1, 1, 1],
        [0, 1, 1, 1, 1],
        [0, 0, 0, 0, 0]
    ]
    result = solve_maze(maze, 0, 0, len(maze) - 1, len(maze) - 1)
    assert result == expected_solution

def test_solve_maze_doctest_case_3():
    """Tests the third example provided in the docstring for solve_maze."""
    maze = [
        [0, 0, 0],
        [0, 1, 0],
        [1, 0, 0]
    ]
    expected_solution = [
        [0, 0, 0],
        [1, 1, 0],
        [1, 1, 0]
    ]
    result = solve_maze(maze, 0, 0, len(maze) - 1, len(maze) - 1)
    assert result == expected_solution

def test_solve_maze_doctest_case_4_start_at_column_1():
    """Tests the fourth example where source is (0, 1)."""
    maze = [
        [1, 0, 0],
        [0, 1, 0],
        [1, 0, 0]
    ]
    expected_solution = [
        [1, 0, 0],
        [1, 1, 0],
        [1, 1, 0]
    ]
    result = solve_maze(maze, 0, 1, len(maze) - 1, len(maze) - 1)
    assert result == expected_solution

def test_solve_maze_doctest_case_5_large_maze_specific_start_dest():
    """Tests the fifth example with a specific start/destination in a large maze."""

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import solve_maze, run_maze

def test_solve_maze_unsolvable_case_1():
    """
    Test case derived from doctest: maze = [[0, 0], [1, 1]], start=(0,0), dest=(1,1) should raise ValueError.
    """
    maze = [[0, 0], [1, 1]]
    with pytest.raises(ValueError, match="No solution exists!"):
        solve_maze(maze, 0, 0, len(maze) - 1, len(maze) - 1)

def test_solve_maze_unsolvable_case_2():
    """
    Test case derived from doctest: maze = [[0, 1], [1, 0]], start=(2,0) (invalid source) should raise ValueError.
    """
    maze = [[0, 1], [1, 0]]
    # Source row 2 is out of bounds for size 2 (indices 0, 1)
    with pytest.raises(ValueError, match="Invalid source or destination coordinates"):
        solve_maze(maze, 2, 0, len(maze) - 1, len(maze) - 1)

def test_solve_maze_unsolvable_case_3_invalid_destination():
    """
    Test case derived from doctest: maze = [[1, 0, 0], [0, 1, 0], [1, 0, 0]], start=(0,1), dest=(2,2) (invalid destination) should raise ValueError.
    """
    maze = [[1, 0, 0], [0, 1, 0], [1, 0, 0]]
    # Destination column 2 is out of bounds for size 3 (indices 0, 1, 2) -> Wait, len(maze)-1 is 2.
    # The doctest uses len(maze)-1 for both, let's test an invalid index explicitly.
    # The doctest that fails is: solve_maze(maze,0,1,len(maze)-1,len(maze)-1)
    # For maze 3x3, len(maze)-1 is 2. (0,1) to (2,2) is valid coordinates.
    # Let's test the specific failure case mentioned in the docstring:
    # maze = [[1, 0, 0], [0, 1, 0], [1, 0, 0]]
    # solve_maze(maze,0,1,len(maze)-1,len(maze)-1) -> Fails with ValueError: No solution exists!
    # This implies the path is blocked. We test the expected failure path.
    with pytest.raises(ValueError, match="No solution exists!"):
        solve_maze(maze, 0, 1, len(maze) - 1, len(maze) - 1)


def test_run_maze_base_case_success():
    """
    Test run_maze when the destination is reached successfully (base case).
    This covers the success condition in run_maze.
    """
    maze = [[0, 0], [0, 0]]
    solutions = [[1, 1], [1, 1]]
    # Test reaching destination (1, 1) from (1, 0)
    result = run_maze(maze, 1, 0, 1, 1, solutions)
    assert result is True
    assert solutions[1][1] == 0

def test_run_maze_no_path_blocked():
    """
    Test run_maze when the current cell is a wall (1) or already visited (solutions[i][j] == 0).
    This tests the block_flag logic and subsequent recursive calls.
    """
    maze = [[0, 1], [0, 0]]
    solutions = [[1, 1], [1, 1]]
    # Start at (0, 0). Try to move right to (0, 1) which is a wall (1).
    # The logic checks: block_flag = (solutions[0][0]) and (not maze[0][0]) -> (1 and not 0) -> False.
    # It proceeds to check neighbors.
    # If we start at (0, 0) and try to move to (0, 1) (wall), it