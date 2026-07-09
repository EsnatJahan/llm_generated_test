import pytest
from source_module import depth_first_search

def test_example_case_1() -> None:
    """
    Tests the first example case provided in the docstring.
    grid = [[0, 0, 0, 0], [1, 1, 0, 0], [0, 0, 0, 1], [0, 1, 0, 0]] should return 2.
    """
    grid = [
        [0, 0, 0, 0],
        [1, 1, 0, 0],
        [0, 0, 0, 1],
        [0, 1, 0, 0]
    ]
    # Expected result from doctest
    expected_count = 2
    result = depth_first_search(grid, 0, 0, set())
    assert result == expected_count

def test_example_case_2() -> None:
    """
    Tests the second example case provided in the docstring.
    grid = [[0, 0, 0, 0, 0], [0, 1, 1, 1, 0], [0, 1, 1, 1, 0], [0, 0, 0, 0, 0]] should return 2.
    """
    grid = [
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0]
    ]
    # Expected result from doctest
    expected_count = 2
    result = depth_first_search(grid, 0, 0, set())
    assert result == expected_count

def test_single_cell_grid() -> None:
    """
    Tests a 1x1 grid where the start is also the end.
    """
    grid = [[0]]
    # Start (0, 0) is the end (0, 0). Should return 1 immediately.
    expected_count = 1
    result = depth_first_search(grid, 0, 0, set())
    assert result == expected_count

def test_grid_with_start_blocked() -> None:
    """
    Tests a grid where the starting cell (0, 0) is blocked (1).
    """
    grid = [
        [1, 0],
        [0, 0]
    ]
    # The initial check `grid[row][col] == 1` should return 0 immediately.
    expected_count = 0
    result = depth_first_search(grid, 0, 0, set())
    assert result == expected_count

def test_grid_with_end_blocked() -> None:
    """
    Tests a grid where the destination cell (bottom right) is blocked (1).
    """
    grid = [
        [0, 0],
        [0, 1]
    ]
    # The base case `if row == row_length - 1 and col == col_length - 1: return 1`
    # is only reached if grid[row][col] is 0. If it's 1, the initial check returns 0.
    expected_count = 0
    result = depth_first_search(grid, 0, 0, set())
    assert result == expected_count

def test_simple_path_grid() -> None:
    """
    Tests a simple grid where only one path exists (no branching).
    """
    grid = [
        [0, 0],
        [0, 0]
    ]
    # Path: (0,0) -> (0,1) -> (1,1) OR (0,0) -> (1,0) -> (1,1). Expected: 2
    expected_count = 2
    result = depth_first_search(grid, 0, 0, set())
    assert result == expected_count

def test_grid_with_internal_blockage() -> None:
    """
    Tests a grid where an internal cell blocks all paths.
    """