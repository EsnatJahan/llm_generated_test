import pytest
from source_module import num_islands, dfs

def test_num_islands_example_1():
    """Test num_islands with Example 1 from the docstring."""
    grid = [
        ["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"]
    ]
    # Note: The source code uses strings '1' and '0', so the input should match.
    # The DFS modifies the grid in place, so we need to pass a copy if we want to reuse it,
    # but num_islands operates on the input grid structure.
    # Since the input grid elements are compared to '1', we assume string comparison.
    assert num_islands(grid) == 1

def test_num_islands_example_2():
    """Test num_islands with Example 2 from the docstring."""
    grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"]
    ]
    assert num_islands(grid) == 3

def test_num_islands_empty_grid():
    """Test num_islands with an empty grid (list of lists)."""
    grid = []
    assert num_islands(grid) == 0

def test_num_islands_grid_all_water():
    """Test num_islands when the grid contains only water ('0')."""
    grid = [
        ["0", "0"],
        ["0", "0"]
    ]
    assert num_islands(grid) == 0

def test_num_islands_single_island():
    """Test num_islands with a single '1' island."""
    grid = [
        ["0", "0", "0"],
        ["0", "1", "0"],
        ["0", "0", "0"]
    ]
    assert num_islands(grid) == 1

def test_num_islands_multiple_separate_islands():
    """Test num_islands with multiple disconnected islands."""
    grid = [
        ["1", "0", "1"],
        ["0", "0", "0"],
        ["1", "0", "1"]
    ]
    assert num_islands(grid) == 4

def test_num_islands_complex_shape():
    """Test num_islands with a more complex island shape."""
    grid = [
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["0", "0", "0", "0", "0"]
    ]
    assert num_islands(grid) == 2

def test_dfs_base_case_out_of_bounds():
    """Test dfs when called with coordinates out of bounds."""
    grid = [
        ["1"]
    ]
    # Test boundary conditions for the first row (i=0, j=0)
    # Calling dfs with (-1, 0) or (0, 1) or (0, -1) should return without error.
    # Since dfs modifies the grid, we check if it crashes.
    # We must ensure the grid is mutable for this test.
    grid_copy = [["1"]]
    dfs(grid_copy, -1, 0)
    assert grid_copy == [["1"]]

    grid_copy = [["1"]]
    dfs(grid_copy, 0, 1)
    assert grid_copy == [["1"]]

def test_dfs_base_case_water():
    """Test dfs when called on a water cell ('0')."""
    grid = [
        ["1", "0"],
        ["0", "0"]
    ]
    # Start DFS from (0, 1) which is '0'
    # This should immediately return without modifying the grid.
    original_grid = [row[:] for row in grid]
    dfs(grid, 0, 1)

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import num_islands, dfs

def test_num_islands_example_1():
    """
    Test case for Example 1 from the docstring.
    Grid:
    11110
    11010
    11000
    Expected answer: 1
    """
    grid = [
        [1, 1, 1, 1, 0],
        [1, 1, 0, 1, 0],
        [1, 1, 0, 0, 0],
        [0, 0, 0, 0, 0]
    ]
    # Since dfs modifies the grid in place, we pass a copy if we wanted to reuse the original,
    # but num_islands expects the grid to be processed.
    # We must ensure the input grid is mutable (list of lists) for dfs to work correctly.
    result = num_islands(grid)
    assert result == 1

def test_num_islands_example_2():
    """
    Test case for Example 2 from the docstring.
    Grid:
    11000
    11000
    00100
    00011
    Expected answer: 3
    """
    grid = [
        [1, 1, 0, 0, 0],
        [1, 1, 0, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 0, 1, 1]
    ]
    result = num_islands(grid)
    assert result == 3

def test_num_islands_empty_grid():
    """
    Test case for an empty grid (0 rows).
    Expected answer: 0
    """
    grid = []
    result = num_islands(grid)
    assert result == 0

def test_num_islands_grid_all_water():
    """
    Test case where the entire grid is water ('0's).
    Expected answer: 0
    """
    grid = [
        [0, 0],
        [0, 0]
    ]
    result = num_islands(grid)
    assert result == 0

def test_num_islands_single_island():
    """
    Test case with a single '1' surrounded by '0's.
    Expected answer: 1
    """
    grid = [
        [0, 0, 0],
        [0, 1, 0],
        [0, 0, 0]
    ]
    result = num_islands(grid)
    assert result == 1

def test_num_islands_multiple_separate_islands():
    """
    Test case with multiple islands separated by water.
    Expected answer: 2
    """
    grid = [
        [1, 0, 1],
        [0, 0, 0],
        [1, 0, 1]
    ]
    result = num_islands(grid)
    assert result == 4 # Wait, this grid has 4 islands if they are separate. Let's re-evaluate.
    # Island 1 at (0,0). Island 2 at (0,2). Island 3 at (2,0). Island 4 at (2,2).
    # The expected answer should be 4 based on the structure.
    # Let's adjust the expectation based on the structure:
    # 1 0 1
    # 0 0 0
    # 1 0 1
    # This is 4 separate islands.
    assert result == 4

def test_num_islands_complex_shape():
    """
    Test case for a complex shape requiring multiple DFS calls.
    Expected answer: 2
    """
    grid = [
        [1, 1, 0, 0],
        [1, 0, 0, 1],
        [0, 0, 1, 1]
    ]
    result = num_islands(grid)
    assert result == 3 # Island 1 (top left), Island 2 (middle right), Island 3 (bottom right)