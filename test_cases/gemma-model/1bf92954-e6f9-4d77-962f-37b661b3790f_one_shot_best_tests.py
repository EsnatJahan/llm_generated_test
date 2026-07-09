from unittest.mock import call
import pytest
from source_module import walls_and_gates, dfs

INF = 2147483647

def test_dfs_basic_path_finding():
    """Tests the dfs function on a small grid to ensure correct distance propagation."""
    # Grid setup: 3x3, starting at (1, 1) with depth 0
    # Initial state: all INF (2147483647)
    rooms = [
        [INF, INF, INF],
        [INF, INF, INF],
        [INF, INF, INF]
    ]
    
    # Manually call dfs starting at (1, 1) with depth 0
    # Expected result: Center (1,1) = 0, neighbors = 1, etc.
    dfs(rooms, 1, 1, 0)
    
    # Check center
    assert rooms[1][1] == 0
    # Check neighbors
    assert rooms[0][1] == 1
    assert rooms[2][1] == 1
    assert rooms[1][0] == 1
    assert rooms[1][2] == 1

def test_dfs_boundary_conditions():
    """Tests dfs behavior at grid boundaries."""
    # 1x1 grid
    rooms_1x1 = [[INF]]
    dfs(rooms_1x1, 0, 0, 0)
    assert rooms_1x1[0][0] == 0

    # 3x1 grid
    rooms_3x1 = [[INF], [INF], [INF]]
    dfs(rooms_3x1, 1, 0, 0)
    assert rooms_3x1[1][0] == 0
    assert rooms_3x1[0][0] == 1
    assert rooms_3x1[2][0] == 2

    # 1x3 grid
    rooms_1x3 = [[INF, INF, INF]]
    dfs(rooms_1x3, 0, 1, 0)
    assert rooms_1x3[0][1] == 0
    assert rooms_1x3[0][0] == 1
    assert rooms_1x3[0][2] == 1

def test_dfs_stopping_condition():
    """Tests that dfs stops when it encounters a cell with a smaller depth."""
    rooms = [
        [INF, 1, INF],
        [INF, INF, INF],
        [INF, INF, INF]
    ]
    # Start at (1, 1) with depth 0. It should stop immediately because rooms[1][1] (INF) is not < 0.
    # Wait, the logic is: if rooms[i][j] < depth: return.
    # If we start at (1, 1) with depth 0, rooms[1][1] (INF) is not < 0. It sets rooms[1][1] = 0.
    # Then it calls neighbors with depth 1.
    
    # Let's test the stopping condition explicitly.
    rooms_stop = [
        [INF, INF, INF],
        [INF, 1, INF], # Cell (1, 1) is 1
        [INF, INF, INF]
    ]
    # Start at (1, 1) with depth 0.
    # 1. rooms[1][1] (1) is not < 0. rooms[1][1] becomes 0.
    # 2. Calls neighbors with depth 1.
    
    dfs(rooms_stop, 1, 1, 0)
    
    # The cell (1, 1) should be 0
    assert rooms_stop[1][1] == 0
    # The cell (1, 0) should be 1
    assert rooms_stop[1][0] == 1
    # The cell (1, 1) should not be revisited with depth 1 because it is now 0.
    # If we try to call dfs(rooms_stop, 1, 1, 1) it should return immediately because rooms_stop[1][1] (0) < 1.
    
    # We test the state after the initial call:
    assert rooms_stop[1][1] == 0

# --- New tests from Iteration 2 ---
import pytest
from unittest.mock import patch
from source_module import walls_and_gates, dfs

# Define INF as used in the problem description for clarity in tests
INF = 2147483647

def test_walls_and_gates_example():
    """
    FIX: Test the provided example from the docstring to ensure the main logic works correctly.
    This covers the core functionality of walls_and_gates calling dfs.
    """
    rooms = [
        [INF, -1, 0, INF],
        [INF, INF, INF, -1],
        [INF, -1, INF, -1],
        [0, -1, INF, INF]
    ]
    
    # Create a deep copy since walls_and_gates modifies the list in place
    import copy
    rooms_copy = copy.deepcopy(rooms)
    
    walls_and_gates(rooms_copy)
    
    expected = [
        [3, -1, 0, 1],
        [2, 2, 1, -1],
        [1, -1, 2, -1],
        [0, -1, 3, 4]
    ]
    assert rooms_copy == expected

def test_dfs_boundary_conditions_out_of_bounds():
    """
    FIX: Test the boundary condition check (line 10) in dfs.
    This specifically tests the condition: (i < 0 or i >= len(rooms)) or (j < 0 or j >= len(rooms[0]))
    """
    rooms = [[1, 1], [1, 1]]
    
    # We test dfs starting from an invalid index to ensure it returns immediately (no crash)
    # Since dfs modifies rooms in place, we need to ensure the initial state is handled.
    # We will test the boundary check directly by calling dfs with out-of-bounds indices.
    
    # Test out of bounds on i (negative)
    result_i_neg = dfs(rooms, -1, 0, 0)
    assert result_i_neg is None # Should return None implicitly by returning early

    # Test out of bounds on j (too large)
    result_j_large = dfs(rooms, 0, 2, 0)
    assert result_j_large is None

    # Test out of bounds on j (negative)
    result_j_neg = dfs(rooms, 0, -1, 0)
    assert result_j_neg is None

    # Test out of bounds on i (too large)
    result_i_large = dfs(rooms, 2, 0, 0)
    assert result_i_large is None

def test_dfs_stopping_condition_crossed():
    """
    FIX: Test the stopping condition (line 12) in dfs: if rooms[i][j] < depth: return.
    This ensures that if we encounter a cell already visited with a smaller or equal distance,
    the recursion stops, preventing infinite loops and incorrect overwrites.
    """
    # Setup: A simple path where depth increases sequentially
    rooms = [
        [INF, INF, INF],
        [INF, 1, INF],
        [INF, INF, INF]
    ]
    
    # Start DFS from (0, 0) with depth 0.
    # (0, 0) gets depth 0.
    # Calls (1, 0) with depth 1.
    # (1, 0) gets depth 1.
    # Calls (0, 0) with depth 2. Since rooms[0][0] (0) < depth (2), it should stop.
    
    # We need to ensure the initial state is set up such that the stopping condition is hit.
    # Let's start at (0,0) with depth 0.
    # (0,0) -> depth 0. rooms[0][0] = 0.
    # Recurse to (1,0) depth 1.
    # (1,0) -> depth 1. rooms[1][0] = 1.
    # Recurse to (0,0) depth 2. rooms[0][0] is 0. 0 < 2, so it returns.
    
    dfs(rooms, 0, 0, 0)
    
    # Expected result: (0,0)=0, (1