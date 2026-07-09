import pytest
from source_module import depth_first_search

def test_depth_first_search_example_case_1():
    """Tests the depth_first_search with the first example grid."""
    grid = [[0, 0, 0, 0], [1, 1, 0, 0], [0, 0, 0, 1], [0, 1, 0, 0]]
    # Known correct value from documentation
    expected_count = 2
    result = depth_first_search(grid, 0, 0, set())
    assert result == expected_count

def test_depth_first_search_example_case_2():
    """Tests the depth_first_search with the second example grid."""
    grid = [[0, 0, 0, 0, 0], [0, 1, 1, 1, 0], [0, 1, 1, 1, 0], [0, 0, 0, 0, 0]]
    # Known correct value from documentation
    expected_count = 2
    result = depth_first_search(grid, 0, 0, set())
    assert result == expected_count

def test_depth_first_search_simple_path():
    """Tests a simple grid where only one path exists (or a clear path)."""
    # 0 0
    # 0 0
    grid = [[0, 0], [0, 0]]
    # Path: (0,0) -> (0,1) -> (1,1) OR (0,0) -> (1,0) -> (1,1). Expected: 2
    expected_count = 2
    result = depth_first_search(grid, 0, 0, set())
    assert result == expected_count

def test_depth_first_search_blocked_path():
    """Tests a grid where a path is blocked, resulting in 0 paths."""
    # 0 1
    # 0 0
    grid = [[0, 1], [0, 0]]
    # Path must go (0,0) -> (1,0) -> (1,1). (0,0) -> (0,1) is blocked. Expected: 1
    expected_count = 1
    result = depth_first_search(grid, 0, 0, set())
    assert result == expected_count

def test_depth_first_search_fully_blocked():
    """Tests a grid where the start is immediately blocked."""
    # 1 0
    # 0 0
    grid = [[1, 0], [0, 0]]
    expected_count = 0
    result = depth_first_search(grid, 0, 0, set())
    assert result == expected_count

def test_depth_first_search_start_blocked():
    """Tests a grid where the starting cell is blocked."""
    # 1 0
    # 0 0
    grid = [[1, 0], [0, 0]]
    expected_count = 0
    result = depth_first_search(grid, 0, 0, set())
    assert result == expected_count

def test_depth_first_search_single_cell_grid():
    """Tests a 1x1 grid (start is also the end)."""
    grid = [[0]]
    expected_count = 1
    result = depth_first_search(grid, 0, 0, set())
    assert result == expected_count

def test_depth_first_search_boundary_condition_top_edge():
    """Tests movement along the top edge."""
    # 0 0 0
    # 0 1 0
    grid = [[0, 0, 0], [0, 1, 0]]
    # Path 1: (0,0)->(0,1)->(0,2)->(1,2) [Blocked by 1 at (1,1)]
    # Path 2: (0,0)->(1,0)->(1,1) [Blocked by 1 at (1,1)]
    # Path 3: (0,0)->(1,0)->(1,1) [Blocked]
    # Let's trace: (0,0) -> (0,1) -> (0,2) -> (1,2)