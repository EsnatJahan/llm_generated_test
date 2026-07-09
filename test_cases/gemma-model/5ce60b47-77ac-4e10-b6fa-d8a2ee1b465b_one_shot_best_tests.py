import pytest
from source_module import num_islands, dfs

def test_num_islands_example_1():
    """Tests the num_islands function with Example 1 from the docstring."""
    grid1 = [
        ["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"]
    ]
    # Note: The implementation modifies the grid in place. We must pass a copy if we want to reuse the original,
    # but since num_islands iterates over the input grid structure, we test the expected count.
    # We need to ensure the input grid elements are compatible with the logic (strings '1'/'0' or integers 1/0).
    # Based on the code `if col == 1:`, the input grid seems to contain strings or integers.
    # Let's assume the input grid contains strings '1' and '0' as per the example structure.
    # The DFS modifies the grid in place.
    
    # Create a deep copy for testing since DFS modifies the grid
    import copy
    grid_copy = copy.deepcopy(grid1)
    result = num_islands(grid_copy)
    assert result == 1

def test_num_islands_example_2():
    """Tests the num_islands function with Example 2 from the docstring."""
    grid2 = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"]
    ]
    import copy
    grid_copy = copy.deepcopy(grid2)
    result = num_islands(grid_copy)
    assert result == 3

def test_num_islands_empty_grid():
    """Tests num_islands with an empty grid (list of lists)."""
    grid = []
    result = num_islands(grid)
    assert result == 0

def test_num_islands_all_water():
    """Tests num_islands when the grid contains only water ('0's)."""
    grid = [
        ["0", "0"],
        ["0", "0"]
    ]
    result = num_islands(grid)
    assert result == 0

def test_num_islands_single_island():
    """Tests num_islands with a single '1' island."""
    grid = [
        ["0", "0", "0"],
        ["0", "1", "0"],
        ["0", "0", "0"]
    ]
    result = num_islands(grid)
    assert result == 1

def test_num_islands_multiple_separate_islands():
    """Tests num_islands with multiple, non-touching islands."""
    grid = [
        ["1", "0", "1"],
        ["0", "0", "0"],
        ["1", "0", "1"]
    ]
    result = num_islands(grid)
    assert result == 4

def test_num_islands_touching_islands():
    """Tests num_islands where islands are connected (should count as one island)."""
    grid = [
        ["1", "1", "0"],
        ["1", "0", "0"],
        ["0", "0", "0"]
    ]
    result = num_islands(grid)
    assert result == 1

def test_num_islands_boundary_case_top_row():
    """Tests island touching the top boundary."""
    grid = [
        ["1", "1"],
        ["0", "0"]
    ]
    result = num_islands(grid)
    assert result == 1

def test_num_islands_boundary_case_bottom_row():
    """Tests island touching the bottom boundary."""
    grid = [
        ["0", "0"],
        ["0", "1"]
    ]
    result = num_islands(grid)
    assert result == 1