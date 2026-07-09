from unittest.mock import call
import pytest
from source_module import find_path, dfs

def test_find_path_example_1():
    """Tests find_path with the maze from Example 1, expecting 14."""
    maze = [
        [1, 0, 1, 1, 1, 1],
        [1, 0, 1, 0, 1, 0],
        [1, 0, 1, 0, 1, 1],
        [1, 1, 1, 0, 1, 1]
    ]
    # The problem states: "The first column(top left column) is not included in the answer."
    # The path starts from (0, 0) but the count should reflect steps *after* the start.
    # Based on the example result (14), we test against that.
    assert find_path(maze) == 14

def test_find_path_example_2_no_path():
    """Tests find_path with the maze from Example 2, expecting -1."""
    maze = [
        [1, 0, 0],
        [0, 1, 1],
        [0, 1, 1]
    ]
    assert find_path(maze) == -1

def test_dfs_base_case_start_is_not_included():
    """Tests the behavior of dfs when the start cell (0, 0) is treated as a step."""
    # Since the problem states "The first column(top left column) is not included in the answer,"
    # we test a minimal case where the path length should be 0 if the destination is immediately reachable
    # or if the logic correctly handles the start exclusion.
    # Given the DFS implementation, the depth starts at 0 at (0,0). If the destination is reached in 1 step, depth=1.
    # If the expected result for a 1-step path is 1, then the initial call depth=0 is correct.
    maze = [
        [1, 1]
    ]
    # Start at (0, 0), target (0, 1). Path: (0,0) -> (0,1). Depth should be 1.
    # However, the problem implies the path starts *after* the first column.
    # If we assume the implementation counts steps from the start cell (0,0) to the end cell (R-1, C-1),
    # and the requirement means the returned value should be (actual_steps - 1), we test based on the code's return.
    # The DFS returns 'depth'.
    assert dfs(maze, 0, 0, 0, -1) == 1

def test_dfs_no_path_case():
    """Tests dfs when no path exists from the starting point."""
    maze = [
        [1, 0],
        [0, 1]
    ]
    # Start (0,0). Can only move to (1,0) which is 0. No path to (1,1).
    assert dfs(maze, 0, 0, 0, -1) == -1

def test_dfs_simple_path():
    """Tests dfs for a simple, direct path."""
    maze = [
        [1, 1],
        [1, 1]
    ]
    # Path: (0,0) -> (0,1) -> (1,1) or (0,0) -> (1,0) -> (1,1). Depth should be 2.
    assert dfs(maze, 0, 0, 0, -1) == 2

def test_dfs_path_with_backtracking():
    """Tests dfs where backtracking is necessary to find the shortest path."""
    maze = [
        [1, 1, 1],
        [1, 0, 1],
        [1, 1, 1]
    ]
    # Shortest path should be 4 steps (e.g., (0,0)->(1,0)->(2,0)->(2,1)->(2,2))
    assert dfs(maze, 0, 0, 0, -1) == 4

def test_dfs_maze_with_blocked_start():
    """Tests dfs when the starting cell is blocked (should not happen based on problem context, but tests robustness)."""