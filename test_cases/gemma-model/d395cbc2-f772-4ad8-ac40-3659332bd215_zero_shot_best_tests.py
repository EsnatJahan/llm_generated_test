from __future__ import annotations
import pytest
from source_module import solve_maze, run_maze

def test_solve_maze_doctest_case_1():
    """Tests the first doctest case for solve_maze."""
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
    """Tests the second doctest case for solve_maze."""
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
    """Tests the third doctest case for solve_maze."""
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

def test_solve_maze_doctest_case_4():
    """Tests the fourth doctest case for solve_maze."""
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

def test_solve_maze_complex_case():
    """Tests the complex maze case from the doctest."""

# --- New tests from Iteration 2 ---
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import solve_maze, run_maze

def test_solve_maze_invalid_coordinates():
    """
    Test case to ensure solve_maze raises ValueError for invalid source or destination coordinates,
    as demonstrated in the doctests.
    """
    # FIX: Test case for invalid source coordinates (row out of bounds)
    maze = [[0, 0], [0, 0]]
    with pytest.raises(ValueError, match="Invalid source or destination coordinates"):
        solve_maze(maze, 2, 0, 1, 1)

    # FIX: Test case for invalid destination coordinates (column out of bounds)
    with pytest.raises(ValueError, match="Invalid source or destination coordinates"):
        solve_maze(maze, 0, 0, 1, 2)

def test_solve_maze_no_solution_exists():
    """
    Test case to ensure solve_maze raises ValueError when no path exists,
    as demonstrated by the doctests for unsolvable mazes.
    """
    # FIX: Test case from doctest where no solution exists
    maze = [[0, 0], [1, 1]]
    with pytest.raises(ValueError, match="No solution exists!"):
        solve_maze(maze, 0, 0, 1, 1)

    # FIX: Test case from doctest where no solution exists
    maze_2 = [[0, 1], [1, 0]]
    with pytest.raises(ValueError, match="No solution exists!"):
        solve_maze(maze_2, 0, 0, 1, 1)

def test_solve_maze_successful_path_case_1():
    """
    Test case derived from the first successful doctest example to ensure correct path finding.
    """
    # FIX: Test case derived from doctest 1
    maze = [
        [0, 1, 0, 1, 1],
        [0, 0, 0, 0, 0],
        [1, 0, 1, 0, 1],
        [0, 0, 1, 0, 0],
        [1, 0, 0, 1, 0]
    ]
    expected = [
        [0, 1, 1, 1, 1],
        [0, 0, 0, 0, 1],
        [1, 1, 1, 0, 1],
        [1, 1, 1, 0, 0],
        [1, 1, 1, 1, 0]
    ]
    result = solve_maze(maze, 0, 0, 4, 4)
    assert result == expected

def test_solve_maze_successful_path_case_2():
    """
    Test case derived from the second successful doctest example.
    """
    # FIX: Test case derived from doctest 2
    maze = [
        [0, 1, 0, 1, 1],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0]
    ]
    expected = [
        [0, 1, 1, 1, 1],
        [0, 1, 1, 1, 1],
        [0, 1, 1, 1, 1],
        [0, 1, 1, 1, 1],
        [0, 0, 0, 0, 0]
    ]
    result = solve_maze(maze, 0, 0, 4, 4)
    assert result == expected

def test_solve_maze_successful_path_case_3():
    """
    Test case derived from the third successful doctest example.
    """
    # FIX: Test case derived from doctest 3
    maze = [
        [0, 0, 0],
        [0, 1, 0],
        [1, 0, 0]
    ]