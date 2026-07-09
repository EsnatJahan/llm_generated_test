import pytest
from source_module import walls_and_gates, dfs

INF = 2147483647

def test_walls_and_gates_example_case():
    """Tests the walls_and_gates function with the example provided in the docstring."""
    rooms = [
        [INF, -1, 0, INF],
        [INF, INF, INF, -1],
        [INF, -1, INF, -1],
        [0, -1, INF, INF]
    ]
    
    # Create a deep copy for testing since walls_and_gates modifies the list in place
    import copy
    original_rooms = copy.deepcopy(rooms)
    
    walls_and_gates(rooms)
    
    expected_rooms = [
        [3, -1, 0, 1],
        [2, 2, 1, -1],
        [1, -1, 2, -1],
        [0, -1, 3, 4]
    ]
    assert rooms == expected_rooms

def test_walls_and_gates_simple_case():
    """Tests walls_and_gates on a simple grid with a single gate."""
    rooms = [
        [INF, INF, -1],
        [INF, 0, INF]
    ]
    
    walls_and_gates(rooms)
    
    # Expected: Gate at (1, 1) should be 0. (0, 0) -> 1, (0, 1) -> 1, (1, 0) -> 1, (1, 2) -> 1
    expected_rooms = [
        [1, 1, -1],
        [1, 0, 1]
    ]
    assert rooms == expected_rooms

def test_walls_and_gates_no_gate_impossible_reach():
    """Tests a case where a gate is unreachable (should result in INF)."""
    rooms = [
        [INF, -1, INF],
        [-1, -1, INF],
        [INF, -1, INF]
    ]
    
    # Since there are no gates (0), no DFS should be triggered, and INF should remain.
    # However, the logic implies that if no 0 exists, nothing changes.
    walls_and_gates(rooms)
    
    expected_rooms = [
        [INF, -1, INF],
        [-1, -1, INF],
        [INF, -1, INF]
    ]
    assert rooms == expected_rooms

def test_walls_and_gates_single_cell_gate():
    """Tests a grid where the only gate is in a corner."""
    rooms = [
        [0, -1],
        [-1, -1]
    ]
    
    walls_and_gates(rooms)
    
    # Gate at (0, 0) should be 0. (0, 1) -> 1, (1, 0) -> 1, (1, 1) -> 2
    expected_rooms = [
        [0, 1],
        [1, 2]
    ]
    assert rooms == expected_rooms

def test_dfs_base_case_boundary():
    """Tests the dfs function on a 1x1 grid with a gate."""
    rooms = [[0]]
    
    # We test dfs directly, assuming walls_and_gates calls it correctly.
    # Since dfs modifies rooms in place, we check the modification.
    dfs(rooms, 0, 0, 0)
    
    assert rooms == [[0]]

def test_dfs_boundary_out_of_bounds():
    """Tests dfs when called out of bounds (should return silently)."""
    rooms = [[INF, INF], [INF, INF]]
    
    # Test boundary conditions for i and j
    dfs(rooms, -1, 0, 0)
    dfs(rooms, 2, 0, 0)
    dfs(rooms, 0, -1, 0)
    dfs(rooms, 0, 2, 0)

    # Since the function returns None on out of bounds, the rooms should be unchanged
    assert rooms == [[INF, INF], [INF, INF]]

def test_dfs_crossing_condition():
    """Tests the condition where rooms[i][j] < depth causes termination."""
    # Setup: